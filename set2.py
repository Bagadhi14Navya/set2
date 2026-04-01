Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={1,2,3,4,5,6,7}
>>> b={2,3,4,5,6,7,8,9}
>>> a.symmetric_difference_update(b)
>>> a
{1, 8, 9}
>>> b.symmetric_difference_update(a)
>>> b
{1, 2, 3, 4, 5, 6, 7}
>>> #above symmetric_difference_update()
>>> #intersection_update
>>> a={1,2,3,4,5,6,7}
>>> b={2,3,4,5,6,7,8,9}
>>> a.intersection_update(b)
>>> a
{2, 3, 4, 5, 6, 7}
>>> b.intersection_update(a)
>>> b
{2, 3, 4, 5, 6, 7}
>>> #copy()
>>> a={1,2,3,4,5}
>>> a.copy()
{1, 2, 3, 4, 5}
>>> a.clear()
>>> a
set()
>>> a={2,3,4,5}
>>> a.pop()
2
>>> a
{3, 4, 5}
>>> a.pop(3)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.pop(3)
TypeError: set.pop() takes no arguments (1 given)
>>> a.remove(3)
>>> a
{4, 5}
>>> #isdisjoint
>>> a={1,2,3}
>>> b={2,3,4}
>>> a.isdisjoint(b)
False
>>> a={1,2,3}
>>> b={4,5,6}
>>> a.isdisjoint(b)
True
