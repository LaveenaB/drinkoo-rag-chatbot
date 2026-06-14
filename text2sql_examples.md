"""Public routes for products, promotions and delivery zones (no auth required)."""
from fastapi import APIRouter
from app.database import fetch_all

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/products")
def get_products():
    return fetch_all(
        "SELECT product_id, product_code, product_name, category, flavor, "
        "size_ml, sugar_g_per_100ml, calories_per_100ml, price_inr, "
        "is_bulk_available, description FROM products WHERE is_active=1 ORDER BY category, product_name"
    )


@router.get("/promotions")
def get_promotions():
    return fetch_all(
        "SELECT promo_code, title, description, discount_pct, min_qty, valid_until "
        "FROM promotions WHERE is_active=1 AND valid_until >= DATE('now') ORDER BY discount_pct DESC"
    )


@router.get("/delivery")
def get_delivery_zones():
    return fetch_all(
        "SELECT state_name, region, cities, same_day, delivery_days "
        "FROM delivery_zones WHERE is_active=1 ORDER BY region, state_name"
    )
