from pathlib import Path
from uuid import uuid4

from werkzeug.utils import secure_filename

from ..config.db import db
from .models import Product, ProductImage


class ProductService:
    @staticmethod
    def get_products(page, limit):
        pass

    @staticmethod
    def get_product_by_id(id):
        pass

    @staticmethod
    def create_product(data):
        def to_cents(dec):
            return int(dec * 100) if dec is not None else None

        upload_folder = Path("static/uploads/products")
        upload_folder.mkdir(parents=True, exist_ok=True)

        product = Product(
            status=data.status.data,
            name=data.name.data,
            sku=data.sku.data,
            description=data.description.data or None,
            price_cents=to_cents(data.price.data),
            rental_price_cents=to_cents(data.rental_price.data),
            rental_compare_at_price_cents=to_cents(data.rental_compare_at_price.data),
        )

        uploaded_files = []
        try:
            db.session.add(product)
            db.session.flush()

            image_number = 0
            for file in data.images.data or []:
                if not file or not file.filename:
                    continue

                image_number += 1

                extension = Path(secure_filename(file.filename)).suffix.lower()
                filename = f"{uuid4().hex}{extension}"
                file_path = upload_folder / filename
                file.save(file_path)
                uploaded_files.append(file_path)

                image = ProductImage(
                    product_id=product.id,
                    path=f"uploads/products/{filename}",
                    alt_text=f"{product.name} Image {image_number}",
                )

                db.session.add(image)

            db.session.commit()

        except Exception:
            db.session.rollback()

            for file_path in uploaded_files:
                file_path.unlink(missing_ok=True)

            raise

        return product

    @staticmethod
    def update_product(id, data):
        pass

    @staticmethod
    def delete_product(id):
        pass
