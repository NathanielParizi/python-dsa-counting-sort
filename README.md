# Counting Sort in Python

Count occurrences by integer offset, enforcing a bucket limit for sparse ranges.

## Worked test case

```python
import unittest
from solution import sort_values

class Example(unittest.TestCase):
    def test_example(self):
        values = [5, -2, 4, 4, 0]
        sort_values(values)
        self.assertEqual(values, [-2, 0, 4, 4, 5])
```

## Big O complexity

O(n + k) time and O(k) auxiliary space for inclusive key range k, assuming constant-cost integer arithmetic.

## Run the tests

```sh
python3 -m unittest -v
```
