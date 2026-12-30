with cte as (
  select * , dense_rank() over(order by amount desc) as "rnk"
  from cloud_costs
)
select distinct amount from cte where rnk<=3;
