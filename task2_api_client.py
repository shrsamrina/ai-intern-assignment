
import requests
import logging
import json


API_URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_fallback_documents():
    # Using sample documents if the API is unavailable
    return [
        {
            "doc_id": 1,
            "title": "Sample Document 1",
            "content": "This is a sample fallback document.",
            "word_count": 6
        },
        {
            "doc_id": 2,
            "title": "Sample Document 2",
            "content": "The API is currently unavailable.",
            "word_count": 5
        }
    ]


def fetch_posts(url=API_URL):
    try:
        logging.info("Sending request to %s", url)

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        posts = response.json()

        if not isinstance(posts, list):
            raise ValueError("Expected a list of posts")

        documents = []

        for post in posts[:5]:
            document = {
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": post["body"].replace("\n", " ").strip(),
                "word_count": len(post["body"].split())
            }

            documents.append(document)

        logging.info("Successfully fetched %s documents", len(documents))

        return documents

    except requests.exceptions.Timeout:
        logging.error("The API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Could not connect to the API.")

    except requests.exceptions.HTTPError as error:
        logging.error("HTTP error: %s", error)

    except requests.exceptions.RequestException as error:
        logging.error("Request failed: %s", error)

    except (ValueError, KeyError, TypeError, AttributeError) as error:
        logging.error("Unexpected response format: %s", error)

    # Keeps the program running even if the request fails
    logging.warning("Using fallback documents.")

    return get_fallback_documents()


def main():
    documents = fetch_posts()

    print("\nRetrieved documents:")
    print(json.dumps(documents, indent=4))

    # Testing error handling
    print("\nTesting fallback:")
    fallback_documents = fetch_posts(API_URL + "/invalid")
    print(json.dumps(fallback_documents, indent=4))


if __name__ == "__main__":
    main()
