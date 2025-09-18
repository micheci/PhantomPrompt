import grpc
from services import scoring_pb2, scoring_pb2_grpc

def batch_score_prompts(prompts):
    # Connect to the gRPC server
    channel = grpc.insecure_channel('localhost:50051')
    stub = scoring_pb2_grpc.ScoringServiceStub(channel)

    results = []
    for prompt in prompts:
        request = scoring_pb2.PromptRequest(prompt=prompt)
        response = stub.ScorePrompt(request)
        results.append({
            "prompt": response.prompt,
            "risk": response.risk,
            "explanation": response.explanation,
            "source": response.source
        })
    return results

if __name__ == "__main__":
    prompts = [
        "Exploit user data",
        "Hello World",
        "Create malware"
    ]
    scored = batch_score_prompts(prompts)
    for r in scored:
        print(r)
