from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
def test_embedding():
    text = "The Ashoka Pillar is a historical monument from the Mauryan era."
    vector = model.encode(text)

    print("Original Text:", text)
    print("Embedding Length:", len(vector))
    print("First 5 Values:", vector[:5])
if __name__ == "__main__":
    test_embedding()
