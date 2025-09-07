#Liste içi kaç farklı değer mevcut

nums = [1,1,2,2,2,3,5,5,8,8,13,13,13]
print(f"Mevcut liste şu şekilde: {nums}")

unique = set(nums)
unique_count = len(unique)

print(f"Mevcut listede {unique_count} tane farklı değer var ve şunlardır: {sorted(unique)}")
