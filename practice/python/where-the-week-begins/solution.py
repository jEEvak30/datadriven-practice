def is_rotation(pattern, other):
  if len(pattern) != len(other):
    return False
  temp = pattern+pattern
  if other in temp:
    return True
  elif pattern == other:
    return True
  else:
    return False
  
  
