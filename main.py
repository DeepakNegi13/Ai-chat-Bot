from chat import response

def main() -> str:
  prev_data = [{}]
  while True:
    question = input("Ask the question to the chatbot: ")
    if question == "/bye":
      break
    output = response(question,prev_data)
    print(output)                                                                             
    pair = {
      question:output
    }
    prev_data.append(pair)
    print()
if __name__=="__main__":
  main()