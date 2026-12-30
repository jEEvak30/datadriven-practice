-- with cte as(
--   select p.category , 
--     sum(quantity) over(partition by p.product_id) as "products_sold",
--     sum(total_amount) over(partition by p.product_id) as "total_revenue"
  
--   from transactions t left join products p
--   on t.product_id = p.product_id
--   WHERE p.in_stock =1
-- )

-- select * from cte ;



select category , count(distinct t.product_id) as "products_sold",
  round(sum(t.total_amount),3) as "total_revenue"
  from transactions t join products p
  on t.product_id = p.product_id
  where p.in_stock =1
  group by p.category
  order by total_revenue desc
