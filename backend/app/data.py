DOCS=[
 {"id":"doc-aws-lambda","title":"AWS Lambda","text":"AWS Lambda runs code without managing servers and scales automatically with each request."},
 {"id":"doc-api-gateway","title":"Amazon API Gateway","text":"Amazon API Gateway creates, publishes and secures REST and HTTP APIs at any scale."},
 {"id":"doc-s3","title":"Amazon S3","text":"Amazon S3 stores objects in buckets and can host static websites such as a React build."},
 {"id":"doc-rag","title":"Retrieval Augmented Generation","text":"RAG retrieves relevant documents first, then grounds the generated answer in those documents."},
 {"id":"doc-evals","title":"LLM Evaluation","text":"Evaluation suites measure recall, groundedness, correctness and latency against labelled cases."},
 {"id":"doc-react","title":"React and TypeScript","text":"React builds component user interfaces and TypeScript adds static types to JavaScript."},
]
CASES=[
 {"id":"case-lambda","question":"How does AWS Lambda scale?","expected_doc_ids":["doc-aws-lambda"],"expected_contains":["without managing servers"]},
 {"id":"case-rag","question":"What does RAG retrieve before generating?","expected_doc_ids":["doc-rag"],"expected_contains":["relevant documents"]},
 {"id":"case-evals","question":"What do evaluation suites measure?","expected_doc_ids":["doc-evals"],"expected_contains":["recall","latency"]},
 {"id":"case-s3","question":"Where can a React build be hosted on AWS?","expected_doc_ids":["doc-s3"],"expected_contains":["static websites"]},
]
