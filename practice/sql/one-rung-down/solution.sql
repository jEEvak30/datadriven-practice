with cte as (
  select * , dense_rank() over (order by salary desc) as "dr"
  from employees
)
select employee_id , emp_name , department, salary from cte where dr=2;
