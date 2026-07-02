import pytest

@pytest.mark.asyncio
async def test_add_document(rag_service, mock_doc_repo):
    mock_doc_repo.add.side_effect = lambda doc: setattr(doc, 'id', 1) or doc
    doc = rag_service.add_document("test.txt", "/tmp/test.txt")
    assert doc.title == "test.txt"

@pytest.mark.asyncio
async def test_search_context_no_docs(rag_service, mock_embedding_client):
    mock_embedding_client.embed.return_value = [[0.1, 0.2]]
    context = await rag_service.search_context("query")
    assert context == ""
