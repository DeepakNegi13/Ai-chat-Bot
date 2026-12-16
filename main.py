import chat

def main():
  question = input("Ask the question to te chatbot: ")
  response = chat.response(question)
  return response

if __name__ == "__main__":
  response = main()
  print(response)