from fastapi import FastAPI
from pydantic import BaseModel, Field


class CreateProduct(BaseModel):
    id: int
    name: str
    price: float = Field(gt=0)


class UpdateProduct(BaseModel):
    name: str
    price: float = Field(gt=0)


app = FastAPI()
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000},
]


@app.get("/products")
def get_products():
    if not products:
        return {"message": "Danh sách hiện đang trống"}
    return {"data": products, "message": "Lấy toàn bộ danh sách sản phẩm"}


@app.post("/products")
def create_products(product=CreateProduct):
    new_product = {"id": product.id, "name": product.name, "price": product.price}

    products.append(new_product)

    return {"message": "Thêm sản phẩm mới thành công", "data": new_product}


@app.delete("/products/{product_id}")
def del_product_id(product_id):
    product = [product for product in products if str(product["id"]) == product_id]

    if not product:
        return {"detail": "Product not found"}

    products.remove(product)
    return {"detail": "Xóa thành công", "data": product}

