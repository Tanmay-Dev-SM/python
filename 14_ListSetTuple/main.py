#List

# Ordered, mutable collection
# Allows Duplicates
# my_list = [1, 2, 3]
# Example 

my_list = [1, 2, 3]

my_list.append(4)
my_list.remove(2)
my_list[0] = 10
print(my_list)

#Set 

# Unordered, mutable collection of unique elements.
# No duplicates, no indexing.
# Syntax: my_set = {1, 2, 3}
# Example

my_set = {1, 2, 3}
my_set.add(4)
my_set.discard(2)
print(my_set)

#Tuple

# Ordered, immutable collection
# Allows duplicates
# Syntax: my_tuple = (1, 2, 3)
# Example

my_tuple = (1, 2, 3)
print(my_tuple[0]) 
print(len(my_tuple))

#Some common methods for the above collections

#List
# append(x) → Add element at end.

# extend(iterable) → Add multiple elements.

# insert(i, x) → Insert at position i.

# remove(x) → Remove first occurrence.

# pop(i) → Remove and return element at index (default last).

# sort() → Sort list in place.

# reverse() → Reverse list.

# count(x) → Count occurrences.

# index(x) → Return index of first occurrence.
# Use cases: dynamic ordered data, stacks, queues, sequence storage.

#Set
# add(x) → Add element.

# remove(x) / discard(x) → Remove element.

# union(s2) → Combine sets.

# intersection(s2) → Common elements.

# difference(s2) → Elements in one but not other.

# issubset(s2) / issuperset(s2) → Check relation.
# Use cases: fast membership test, removing duplicates, set operations.

#Tuple
# count(x) → Count occurrences.

# index(x) → Find index.
# Use cases: fixed data, dictionary keys, function return of multiple values.

# | Feature             | List       | Set              | Tuple         |
# | ------------------- | ---------- | ---------------- | ------------- |
# | **Access by index** | O(1)       | Not supported    | O(1)          |
# | **Search (x in …)** | O(n)       | **O(1)** average | O(n)          |
# | **Insertion**       | O(1) (end) | O(1) average     | Not allowed   |
# | **Deletion**        | O(n)       | O(1) average     | Not allowed   |
# | **Memory use**      | High       | Moderate         | **Low**       |
# | **Mutability**      | Mutable    | Mutable          | **Immutable** |
# | **Order preserved** | Yes        | No               | Yes           |
# | **Duplicates**      | Allowed    | **Not allowed**  | Allowed       |
