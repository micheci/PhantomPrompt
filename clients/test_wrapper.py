from clients.grpc_client import score_prompt_via_grpc

result = score_prompt_via_grpc("Exploit user data")
print(result)
