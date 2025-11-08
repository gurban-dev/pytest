# In the function header (the first line of the function)
# notice that the following type annotation is written:
# x: int

# This indicates that the parameter x is expected to be of
# type int.

# -> int indicates that the function is expected to return
# an integer.
def inc(x: int) -> int:
  return x + 1

def test_answer1():
  assert inc(3) == 5

def test_answer2():
  # This test passes because 4 is indeed returned by
  # the inc() function when 3 is passed as an argument.
  assert inc(3) == 4