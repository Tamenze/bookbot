import sys
from stats import get_num_words, get_char_count, get_sorted_char_count

def get_book_text(filepath):

  file_contents = ""
  with open(filepath) as f:
    file_contents = f.read()

  return file_contents




def main():
  #arg length error fallback
  if len(sys.argv) != 2: 
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)


  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {sys.argv[1]}...")

  print("----------- Word Count ----------")
  text = get_book_text(sys.argv[1])
  num_words = get_num_words(text)
  print(f"Found {num_words} total words")


  print("--------- Character Count -------")
  char_dict = get_char_count(text)
  sorted_char_list = get_sorted_char_count(char_dict)
  
  for d in sorted_char_list: 
    for k, v in d.items():
      print(f"{k}: {v}")

  print("============= END ===============")


main()
