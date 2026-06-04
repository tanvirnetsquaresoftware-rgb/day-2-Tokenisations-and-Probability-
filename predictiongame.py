data = """
i love python
i love machine learning
i love artificial intelligence
python is easy
python is powerful
machine learning is amazing
artificial intelligence is future
"""

words = data.lower().split()
word_list = {}

for i in range(len(words)-1):
    first = words[i]
    second = words[i+1]

    if first not in word_list:
        word_list[first] = []

    word_list[first].append(second)


def predict(word):
    word = word.lower()

    if word not in word_list:
        return "I don't know this word"

    possible_words = word_list[word]
    count = {}

    for i in possible_words:
        if i not in count:
            count[i] = 1
        else:
            count[i] += 1

    total = len(possible_words)
    highest_probability = 0
    answer = ""

    print("\nProbability:")

    for i in count:
        probability = count[i] / total

        print(i,":",round(probability*100,2),"%")

        if probability > highest_probability:
            highest_probability = probability
            answer = i

    return answer


while True:
    user = input("\nEnter word: ")

    if user == "exit":
        break

    result = predict(user)

    print("Prediction:",result)