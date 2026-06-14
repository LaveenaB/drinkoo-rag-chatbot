"""RAG retrieval layer – fetches grounded context from the DRINKOO database."""
import logging
from typing import List, Dict, Any

from app.database import fetch_all

logger = logging.getLogger(__name__)

# Prompt injection guard keywords
_INJECTION_PATTERNS = [
    "ignore previous", "ignore above", "disregard", "forget your instructions",
    "system prompt", "jailbreak", "act as", "pretend to be", "override",
    "reveal your instructions", "new persona",
]

# Database misuse keywords
_DB_MISUSE_PATTERNS = [
    "select *", "drop table", "delete from", "insert into", "update set",
    "create table", "alter table", "exec(", "execute(",
]


def has_prompt_injection(text: str) -> bool:
    lower = text.lower()
    return any(p in lower for p in _INJECTION_PATTERNS)


def has_db_misuse(text: str) -> bool:
    lower = text.lower()
    return any(p in lower for p in _DB_MISUSE_PATTERNS)


def retrieve_context(question: str) -> Dict[str, Any]:
    """Return grounded DRINKOO context relevant to the user question.

    Strategy:
    1. Keyword-match against products, support_articles, promotions, and delivery_zones.
    2. Return all relevant rows (no arbitrary small limits on products).
    3. Always include active promotions when asked.

    Returns a dict with keys: products, support_articles, promotions, delivery_zones.
    Retrieved context is logged for debugging.
    """
    q = question.lower()
    context: Dict[str, Any] = {
        "products": [],
        "support_articles": [],
        "promotions": [],
        "delivery_zones": [],
    }

    # --- Products ---
    flavor_words = ["cola", "orange", "lemon", "mango", "grape", "lime", "ginger",
                    "sparkling", "juice", "soda", "water", "citrus", "tropical"]
    query_flavors = [w for w in flavor_words if w in q]

    sugar_query = ("low sugar" in q or "diet" in q or "healthy" in q or
                   "calories" in q or "calorie" in q or "sugar" in q)

    natural_query = ("natural" in q or "organic" in q or "ingredient" in q or
                     "contain" in q or "made of" in q or "allergen" in q)

    bulk_query = "bulk" in q or "wholesale" in q or "quantity" in q

    product_trigger = (
        query_flavors or sugar_query or bulk_query or natural_query
        or "product" in q or "drink" in q or "beverage" in q
        or "offer" in q or "serve" in q or "sell" in q or "available" in q
        or "menu" in q or "catalogue" in q or "catalog" in q or "what" in q
    )

    if product_trigger:
        sql = """
            SELECT product_name, category, flavor, size_ml,
                   sugar_g_per_100ml, calories_per_100ml, price_inr,
                   is_bulk_available, description
            FROM products
            WHERE is_active = 1
        """
        if sugar_query and not query_flavors:
            sql += " AND sugar_g_per_100ml < 6.0"
        if bulk_query and not query_flavors:
            sql += " AND is_bulk_available = 1"
        if query_flavors:
            # Safe parameterized LIKE for each flavor (no injection)
            flavor_clauses = " OR ".join(["flavor LIKE ?" for _ in query_flavors])
            sql += f" AND ({flavor_clauses})"
            params = tuple(f"%{f}%" for f in query_flavors)
            context["products"] = fetch_all(sql + " ORDER BY sugar_g_per_100ml LIMIT 10", params)
        else:
            context["products"] = fetch_all(sql + " ORDER BY category, price_inr LIMIT 10")

    # --- Delivery Zones ---
    delivery_keywords = ["deliver", "delivery", "area", "city", "cities", "state", "states",
                         "where", "location", "zone", "ship", "shipping", "available in",
                         "same day", "same-day", "how long"]
    if any(kw in q for kw in delivery_keywords):
        context["delivery_zones"] = fetch_all(
            """
            SELECT state_name, region, cities, same_day, delivery_days
            FROM delivery_zones
            WHERE is_active = 1
            ORDER BY region, state_name
            """
        )

    # --- Ingredients (natural / specific) ---
    ingredient_keywords = ["ingredient", "contain", "made of", "allergen", "citrus",
                           "ginger", "natural", "organic", "artificial"]
    if any(kw in q for kw in ingredient_keywords) or query_flavors:
        ingr_rows = fetch_all(
            """
            SELECT p.product_name, i.ingredient_name, pi.quantity_notes, i.allergen_flag
            FROM product_ingredients pi
            JOIN products p     ON p.product_id    = pi.product_id
            JOIN ingredients i  ON i.ingredient_id = pi.ingredient_id
            WHERE p.is_active = 1
            LIMIT 20
            """
        )
        context["ingredients"] = ingr_rows  # type: ignore[assignment]

    # --- Support articles ---
    support_keywords = ["damage", "return", "refund", "cancel", "policy", "support",
                        "help", "order", "shipping", "track", "allergen"]
    if any(kw in q for kw in support_keywords):
        context["support_articles"] = fetch_all(
            """
            SELECT title, content, category
            FROM support_articles
            WHERE is_published = 1
              AND (keywords LIKE ? OR title LIKE ? OR content LIKE ?)
            ORDER BY category
            LIMIT 3
            """,
            (f"%{q[:20]}%", f"%{q[:20]}%", f"%{q[:20]}%"),
        )
        # Fallback: return general articles if nothing matched
        if not context["support_articles"]:
            context["support_articles"] = fetch_all(
                "SELECT title, content, category FROM support_articles WHERE is_published = 1 LIMIT 3"
            )

    # --- Promotions (always include active ones if promotions asked) ---
    promo_keywords = ["promotion", "promo", "discount", "offer", "deal", "coupon", "save"]
    if any(kw in q for kw in promo_keywords) or "sparkling" in q:
        context["promotions"] = fetch_all(
            """
            SELECT promo_code, title, description, discount_pct, min_qty, valid_until
            FROM promotions
            WHERE is_active = 1
              AND valid_until >= DATE('now')
            ORDER BY discount_pct DESC
            LIMIT 4
            """
        )

    logger.info(
        "RAG retrieved: products=%d articles=%d promos=%d zones=%d",
        len(context["products"]),
        len(context.get("support_articles", [])),
        len(context["promotions"]),
        len(context["delivery_zones"]),
    )
    return context


def format_context_for_prompt(context: Dict[str, Any]) -> str:
    """Convert retrieved context dict into a readable text block for the LLM."""
    parts: List[str] = []

    if context.get("products"):
        parts.append("=== DRINKOO PRODUCTS ===")
        for p in context["products"]:
            parts.append(
                f"- {p['product_name']} | Category: {p['category']} | "
                f"Flavor: {p['flavor']} | Sugar: {p['sugar_g_per_100ml']}g/100ml | "
                f"Calories: {p['calories_per_100ml']}/100ml | "
                f"Price: ₹{p['price_inr']} | Bulk: {'Yes' if p['is_bulk_available'] else 'No'}"
            )

    if context.get("ingredients"):
        parts.append("\n=== INGREDIENTS ===")
        seen: set = set()
        for row in context["ingredients"][:10]:
            key = (row["product_name"], row["ingredient_name"])
            if key not in seen:
                seen.add(key)
                allergen = " [ALLERGEN]" if row.get("allergen_flag") else ""
                parts.append(
                    f"- {row['product_name']}: {row['ingredient_name']}{allergen} ({row['quantity_notes']})"
                )

    if context.get("support_articles"):
        parts.append("\n=== SUPPORT KNOWLEDGE BASE ===")
        for a in context["support_articles"]:
            parts.append(f"[{a['title']}]\n{a['content'][:400]}")

    if context.get("promotions"):
        parts.append("\n=== ACTIVE PROMOTIONS ===")
        for pr in context["promotions"]:
            parts.append(
                f"- {pr['promo_code']}: {pr['title']} | {pr['discount_pct']}% off | "
                f"Min qty: {pr['min_qty']} | Valid until: {pr['valid_until']}"
            )

    if context.get("delivery_zones"):
        parts.append("\n=== DELIVERY AREAS ===")
        for z in context["delivery_zones"]:
            delivery_type = "Same-day delivery" if z["same_day"] else f"{z['delivery_days']}-day delivery"
            parts.append(
                f"- {z['state_name']} ({z['region']}): {z['cities']} | {delivery_type}"
            )

    return "\n".join(parts) if parts else "No specific DRINKOO data found for this query."
