def is_rotation(pattern, other):
  if len(pattern) != len(other):
    return False
  
  temp = pattern[2:] + pattern[0:2]
  
  if other == temp:
    return True
  elif pattern == other:
    return True
  else:
    return False
