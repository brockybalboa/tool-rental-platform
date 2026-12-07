from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .forms import ProductForm
from .services import ProductService

products_bp = Blueprint("products", __name__)


@products_bp.get("/")
def index():
    page = max(0, request.args.get("page", default=0, type=int))
    limit = min(20, max(1, request.args.get("limit", default=20, type=int)))
    try:
        products = ProductService.get_products(page, limit)
    except Exception:
        return abort(500)

    return render_template("admin/products/index.html", products=products), 200


@products_bp.route("/new", methods=["GET", "POST"])
def new():
    form = ProductForm()
    if form.validate_on_submit():
        try:
            product = ProductService.create_product(form)
        except Exception:
            abort(500)

        flash(f"Product created successfully (ID: {product.id})", "success")
        return redirect(url_for("products.index"))

    return render_template("admin/products/new.html", form=form)
