def tftf(a):
	a = a.lower()
	counts = {}
	result = True
	for i in a:
		if i in counts:
			counts[i] +=1
		else:
			counts[i] = 1
		if counts[i] >=2:
			result = False
		else:
			continue
	return result
print(tftf('hello'))
