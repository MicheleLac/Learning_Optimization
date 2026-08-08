# Store Schedule

## 1. Problem Description
A store owner wishes to create the weekly work schedule for its employees. The store is open from 8AM to 8PM every day, and each day is divided into three shifts of 4 hours: morning, afternoon, and evening. There are two roles in the store: cashier and restocker.

Some employees are qualified to do either role, but others can only be a cashier, or a restocker.

There has to be a cashier scheduled at all times, but restocking only takes about 4 hours every day. Hence, for the restocking task we only need to schedule an employee for a single shift every day. This can be any shift, but two restocking shifts cannot be scheduled one after the other. If a restocking is scheduled on the evening shift on Tuesday, for example, we cannot schedule the Wednesday restocking on the morning shift.

An employee that is qualified in both roles can still only be assigned to one role per shift.

Employees cannot work more than 8 hours per day, which is 2 shifts. If they do work 2 shifts in a day, we must ensure that there is no idle time between these shifts—for example, we can’t schedule them on both the morning and the evening shifts of the same day, as they would be idle for 4 hours during the afternoon shift.

## 2. Constraints & Variables
*   **Variables:** the weekly shift schedule along with the role of each employee
*   **Constraints:** [What are the rules/limits?]
*   **Objective:** Finding a valid solution and optionally minimize the shift difference between the employees

## 3. Results & Learnings
This exercises shows how the scheduling problem and various contrants can be clearly stated.
