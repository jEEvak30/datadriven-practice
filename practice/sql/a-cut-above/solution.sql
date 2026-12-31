with cte as(
  select product_id , product_name , category , price,
    avg(price) over(partition by category) as "avg_price"
  from products
)

select * from cte where price > avg_price;
