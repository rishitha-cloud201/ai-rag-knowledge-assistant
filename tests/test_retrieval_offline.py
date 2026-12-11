from unittest.mock import Mock
from app.services.retrieval_service import RetrievalService

def test_empty_collection():
    service = Mock()
    service.collection.count.return_value = 0
    assert RetrievalService(service).retrieve("test") == []
    service.embed_query.assert_not_called()

def test_small_collection():
    service = Mock()
    service.collection.count.return_value = 1
    service.embed_query.return_value = [0.1, 0.2]
    service.collection.query.return_value = {"documents":[["evidence"]],"metadatas":[[{"filename":"sample.txt"}]],"distances":[[0.1]]}
    result = RetrievalService(service).retrieve("test")
    assert result[0]["content"] == "evidence"
    assert service.collection.query.call_args.kwargs["n_results"] == 1
