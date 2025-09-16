from email.quoprimime import body_length
import statistics

def calculate_mean_sentence_length(text): 
  
    text = text.replace('!', '.').replace('?', '.')
      
    punct = ["“", "”", "‘", "’", ",", "\"", "'", "—", "/", "(", ")", ":", ";","-"]
    for p in punct:
        text = text.replace(p, "")
    
    sentences=text.split(". ")
    sentences_length=len(sentences)
    print(sentences_length)

    words=text.split()
    words_length=len(words)
    print(words_length)

    if sentences_length == 0 or words_length == 0:
        return 0.0 
    
    mean_sentence_length=words_length/sentences_length
    return mean_sentence_length


def calculate_mean_word_length(text):

    punct = ["“", "”", "‘", "’", ",", "\"", "'", "—", "/", "(", ")", ":", ";","-"]
    for p in punct:
        text = text.replace(p, "")

    words=text.split()
    words_length=len(words)
    print(words_length)

    if words_length == 0:
        return 0.0  
    
    text=text.replace(" ","") #Prof. did not remove period. .replace(".","")
    print(text)
    characters=len(text)
    print(characters)

    mean_word_length=characters/words_length
    return mean_word_length


if __name__ == '__main__':
    print("=" * 60)
    print("TESTING SUITE FOR LINGUISTIC MEASUREMENT FUNCTIONS")
    print("=" * 60)

    # Test 1: Normal text with multiple sentences
    print("\nTest 1: Normal text with multiple sentences")
    print("-" * 40)
    text1 = "This is a test. This is another test with more words."
    calculated_sentence_length = calculate_mean_sentence_length(text1)
    calculated_word_length = calculate_mean_word_length(text1)
    print(calculated_sentence_length)
    print(calculated_word_length)

    # Test 2: Single sentence (no periods)
    print("\nTest 2: Single sentence (no periods)")
    print("-" * 40)
    text2 = "Hello world!"
    calculated_sentence_length = calculate_mean_sentence_length(text2)
    calculated_word_length = calculate_mean_word_length(text2)
    print(calculated_sentence_length)
    print(calculated_word_length)

    # Test 3: Empty string
    print("\nTest 3: Empty string")
    print("-" * 40)
    text3 = ""
    calculated_sentence_length = calculate_mean_sentence_length(text3)
    calculated_word_length = calculate_mean_word_length(text3)
    print(calculated_sentence_length)
    print(calculated_word_length)

    # Test 4: One single paragraph with multiple sentences and natural punctuation
    print("\nTest 4: One single paragraph with multiple sentences and natural punctuation")
    print("-" * 40)
    text4 = """Singer Neil Young is sometimes visionary, sometimes flaky, sometimes both at once, but he has never been boring. Indeed, Neil Young has weathered runs of critical and popular ambivalence only to be vindicated by being periodically "rediscovered" by young musicians and fans. He has maintained a large following since the early '70s with music in three basic styles — solo acoustic ballads, sweet country rock, and lumbering garage rock (with some experimental music side trips), all topped by his high voice — and he veers from one to another in unpredictable phases. His subject matter also shifts from personal confessions to allusive stories to bouncy throwaways. A dedicated primitivist, Young is constantly proving that simplicity is not always simple."""
    calculated_sentence_length = calculate_mean_sentence_length(text4)
    calculated_word_length = calculate_mean_word_length(text4)
    print(calculated_sentence_length)
    print(calculated_word_length)

    # Test 5: Text read from a txt file
    print("\nTest 5: Text read from a txt file")
    print("-" * 40)
    with open("text.txt", "r", encoding="utf8") as file:
      text = file.read()
    text5 =  text
    calculated_sentence_length = calculate_mean_sentence_length(text5)
    calculated_word_length = calculate_mean_word_length(text5)
    print(calculated_sentence_length)
    print(calculated_word_length)

    print("\n" + "=" * 60)
    print("END OF TESTING SUITE")
    print("=" * 60)

