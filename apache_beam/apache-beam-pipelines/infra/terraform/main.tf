resource "google_storage_bucket" "pipeline_bucket" {
  name     = "your-bucket-name"
  location = "US"
}

resource "google_pubsub_topic" "pipeline_topic" {
  name = "your-topic-name"
}

resource "google_pubsub_subscription" "pipeline_subscription" {
  name  = "your-subscription-name"
  topic = google_pubsub_topic.pipeline_topic.id
}

resource "google_dataflow_job" "pipeline_job" {
  name     = "your-job-name"
  template = "gs://dataflow-templates/your-template-path"
  parameters = {
    inputFile  = "gs://your-bucket-name/input-data"
    outputFile = "gs://your-bucket-name/output-data"
  }
}

output "bucket_name" {
  value = google_storage_bucket.pipeline_bucket.name
}

output "topic_name" {
  value = google_pubsub_topic.pipeline_topic.name
}

output "subscription_name" {
  value = google_pubsub_subscription.pipeline_subscription.name
}