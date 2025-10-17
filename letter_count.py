def countletters(b):
	b = b.lower()
	counts = {}
	for i in b:
		if i in counts:
			counts[i] +=1
		else:
			counts[i] = 1
	return counts
print(countletters('goodbye'))
