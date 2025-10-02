def get_num_words(book_text):
  arr = book_text.split()
  return len(arr)


def get_char_count(book_text):
  lowered_text = book_text.lower()
  #book_text is a string
  count_dict = {}

  for char in lowered_text:
    #if char in dict already, increment up value
    if char in count_dict:
      count_dict[char] += 1 
    else:
      #else, add key to dict with starting value of 1
      count_dict[char] = 1

  return count_dict 


#char_dict: {'p': 6121, 'r': 20818, 'o': 25225, ...
def get_sorted_char_count(char_dict):
  list_of_dicts = []

  def sort_on(d):
    return list(d.values())[0]

  for char in char_dict:
    if char.isalpha():
      list_of_dicts.append({char: char_dict[char]})
  

  list_of_dicts.sort(reverse=True, key=sort_on)  #sorts in place

  return list_of_dicts
