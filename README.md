# Employee Attrition

**People analytics · Power BI and DAX · IBM fictional HR sample**

How does the share of employees marked as having left vary by overtime, tenure, or department? This descriptive dashboard uses the IBM training sample.

![Unlisted Employee Attrition dashboard captured for review](assets/dashboard.jpg)

The sample contains **1,470 fictional employees**. Of those, **237** are marked as having left, a sample share of **16.12%**. The share is 30.53% in the overtime group and 10.44% in the other group. The snapshot gives no departure dates. Role, pay and tenure may affect the observed difference.

| Measure | Definition |
| --- | --- |
| Employees | Unique sample employee count |
| Leavers | Employees whose attrition status is Yes |
| Attrition share | Leavers ÷ employees in the filtered group |
| Average job satisfaction | Sum of recorded scores ÷ employees |

The employee fact is grouped by tenure, overtime, and department. The employee key is used only for uniqueness checks.

~~~dax
Attrition Share = DIVIDE(SUM(Facts[Left]), SUM(Facts[Employees]))
~~~

Download IBM’s [original mirrored CSV](https://github.com/IBM/employee-attrition-aif360/blob/master/data/emp_attrition.csv) and run:

~~~sh
python reproduce.py /path/to/emp_attrition.csv
~~~

The public case-study page also links to the live dashboard. The underlying CSV remains available from IBM. This repository uses the fictional sample to demonstrate descriptive analytics; the result is not an attrition estimate for a real employer.

[Website case study](https://aalaklabi.com/en/work/employee-attrition/) · [Interactive dashboard](https://aalaklabi.com/dashboards/employee-attrition/) · [Source and dictionary](DATA.md) · [Original Power BI measures](original-measures.dax)
