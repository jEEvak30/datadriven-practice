def summarize_numbers(nums):

  if not nums:
    return {"mean": None, "median": None, "modes": []}

  result = {"mean": 0, "median": 0, "modes": []}

  result["mean"] = sum(nums) / len(nums)

  s = sorted(nums)
  n = len(nums)

  if n % 2 == 0:
    result["median"] = (s[n//2 - 1] + s[n//2]) / 2
  else:
    result["median"] = s[n//2]

  count = {}

  for i in nums:
    if i not in count:
      count[i] = 1
    else:
      count[i] += 1

  maximum = max(count.values())

  for k, v in count.items():
    if v == maximum:
      result["modes"].append(k)
  result["modes"].sort()

  return result
