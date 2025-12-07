from agents import function_tool
from utils import qdrant, get_embedding, COLLECTION_NAME

@function_tool
def retrieve(query):
    embedding = get_embedding(query)
    result = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding,
        limit=5
    )
    return [point.payload["text"] for point in result.points]

if __name__ == "__main__":
    print(retrieve("What data do you have?"))