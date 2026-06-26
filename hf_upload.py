from huggingface_hub import HfApi

api = HfApi()

api.upload_folder(
    folder_path="/content/SuperKart_Project",
    repo_id="surapareddy/superkart-space",
    repo_type="space"
)

print("Deployment files uploaded successfully!")
