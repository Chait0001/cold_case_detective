import os

def load_evidence(folder_path="evidence"):
    documents = []

    for filename in os.listdir(folder_path):
        filepath = os.path.join(folder_path, filename)

        with open(filepath, "r") as f:
            text = f.read()

        doc_object = {
            "content": text,
            "source": filename
        }

        documents.append(doc_object)

    return documents


if __name__ == "__main__":
    docs = load_evidence()
    print(docs[0])
