while True:
  response = input("Typer 'exit' to stop : ")
  if response.lower() == 'exit':
    print("Goodbye!")
    break
  else:
    print("You typed:", response)