tags = {"hot", "sweet"}
tags.add("milk")
tags.add("hot")            # already there → nothing happens
tags.discard("sweet")
print(tags)
