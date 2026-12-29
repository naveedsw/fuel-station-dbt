select product_code, product
from {{ source('fuel_raw', 'products') }}
