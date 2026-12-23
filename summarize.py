from google import genai


client = genai.Client(api_key='xxxxxxxxxxxxxxxxxxxxxxx')

with open("sample.txt", "r", encoding="utf-8") as file:
    long_text = file.read()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=f"Please summarize the following text:\n\n{long_text}"
)

print("\n--- SUMMARY ---\n")
print(interaction.output_text)