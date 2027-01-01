# Batch API

Batch Inference (Batch API) is an offline, large-scale data processing solution for workloads that do not require real-time responses. The interface is OpenAI-compatible and is well suited for scenarios such as model evaluation, data labeling, and batch regression testing. You can create asynchronous jobs via the SDK or the console. Key advantages:

- ⭐ **Lower cost**: Batch Inference (Batch API) is priced at 50% of the real-time API

> Models supported for batch inference: `mimo-v2.6-pro`, `mimo-v2.6-flash`,when using the batch inference service for model calls, the model name must be in lowercase.

- ⭐ **Off-peak smart scheduling**: After a job is submitted, the system automatically schedules it for execution during off-peak hours(1:00 AM to 8:00 AM), making full use of idle compute

- ⭐ **Flexible usage**: Two ways to use it — API and console — supporting full lifecycle job management through either the API or the Open Platform console

- ⭐ **OpenAI compatible**: The API protocol is identical to OpenAI's, making migration from OpenAI Batch simple

## Applicable Scenarios

<table>

<thead>
<tr>
<th>Scenario</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>**Data labeling**</td>
<td>Label large volumes of text and images</td>
</tr>
<tr>
<td>**Model evaluation**</td>
<td>Benchmark testing, regression validation</td>
</tr>
<tr>
<td>**Content moderation**</td>
<td>Offline batch classification and filtering</td>
</tr>
<tr>
<td>**Batch generation**</td>
<td>Summarization, translation, structured extraction</td>
</tr>
<tr>
<td>**Academic research**</td>
<td>Large-scale data experiments, research data processing</td>
</tr>
</tbody>
</table>

## Batch Inference API Pricing

Xiaomi MiMo API pay-as-you-go billing uses a regular Open Platform API Key and deducts from your account balance based on actual token usage. It is not interchangeable with Token Plan package quotas.

Billing notes

- Batch Inference (Batch API) price = real-time API price × 50%

- Billing unit: CNY per million tokens (Mainland China); USD per million tokens (Overseas)

- Cache hits: When the request's prefix content hits the Prompt Cache, billing uses the cache-hit price

- Batch inference currently supports the `mimo-v2.6-pro` and `mimo-v2.6-flash` models. Pricing for both models in Mainland China and overseas is listed below

- API Key format for batch inference: sk-xxxxx. Go to [API Keys](https://mimo.mi.com/platform/console/api-keys) to create an API Key.

**Mainland China pricing**

<table>

<thead>
<tr>
<th>Inference type</th>
<th colspan="3">Real-time Inference API</th>
<th colspan="3">Batch Inference API</th>
</tr>
</thead>
<tbody>
<tr>
<td>MiMo-V2.6 Series</td>
<td>Input (cache hit)</td>
<td>Input (cache miss)</td>
<td>Output</td>
<td>Input (cache hit)</td>
<td>Input (cache miss)</td>
<td>Output</td>
</tr>
<tr>
<td>`mimo-v2.6-pro`</td>
<td>¥0.025</td>
<td>¥3.00</td>
<td>¥6.00</td>
<td>¥0.0125</td>
<td>¥1.50</td>
<td>¥3.00</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>¥0.02</td>
<td>¥1.00</td>
<td>¥2.00</td>
<td>¥0.01</td>
<td>¥0.50</td>
<td>¥1.00</td>
</tr>
</tbody>
</table>

**Overseas pricing**

<table>

<thead>
<tr>
<th>Inference type</th>
<th colspan="3">Real-time Inference API</th>
<th colspan="3">Batch Inference API</th>
</tr>
</thead>
<tbody>
<tr>
<td>MiMo-V2.6 Series</td>
<td>Input (cache hit)</td>
<td>Input (cache miss)</td>
<td>Output</td>
<td>Input (cache hit)</td>
<td>Input (cache miss)</td>
<td>Output</td>
</tr>
<tr>
<td>`mimo-v2.6-pro`</td>
<td>$0.0036</td>
<td>$0.435</td>
<td>$0.87</td>
<td>$0.0018</td>
<td>$0.2175</td>
<td>$0.435</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>$0.0028</td>
<td>$0.14</td>
<td>$0.28</td>
<td>$0.0014</td>
<td>$0.07</td>
<td>$0.14</td>
</tr>
</tbody>
</table>

## Getting Started with Batch Inference

### Prerequisites

Before using Batch Inference (Batch API), complete the following steps:

<table>

<thead>
<tr>
<th>Step</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>1. Register an account</td>
<td>Register a Xiaomi MiMo Open Platform account</td>
</tr>
<tr>
<td>2. Real-name verification</td>
<td>Complete real-name verification</td>
</tr>
<tr>
<td>3. Top up balance</td>
<td>Top up your account balance (Batch API deducts from your balance)</td>
</tr>
<tr>
<td>4. Get an API Key</td>
<td>Create a usable API Key<br /><blockquote>- Batch task Created via API: use the API Key you created<br />- Batch task Created via the console: attached to the platform's default API Key by default; no need to use your own API Key</blockquote></td>
</tr>
<tr>
<td>5. Get the Base URL</td>
<td>Get the Base URL,Go to the [Batch Inference](https://mimo.mi.com/platform/console/batch) page to get it</td>
</tr>
</tbody>
</table>

### Step 1: Prepare the File

Prepare your data file in JSONL format (JSON Lines — one JSON object per line) following the file format requirements below. Each line contains the details of a single API request.

#### File Examples

Below is an example of an input file containing 2 requests (a `.jsonl` file), corresponding to the 3 supported endpoint formats. **Note: when using batch inference via the console, only the OpenAI | completions file format is currently supported for upload. Using the API is more flexible and supports all 3 file formats.** 

Base URL: Go to the [Batch Inference](https://mimo.mi.com/platform/console/batch) page to get it

**OpenAI | completions,** [**download sample file**](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/others/input-completions.jsonl)

```json
{"custom_id": "request-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "mimo-v2.6-flash", "messages": [{"role": "user", "content": "Hello"}]}}
{"custom_id": "request-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "mimo-v2.6-pro", "messages": [{"role": "user", "content": "World"}]}}
```

**OpenAI | responses,** [**download sample file**](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/others/input-responses-update.jsonl)

```json
{"custom_id": "request-1", "method": "POST", "url": "/v1/responses", "body": {"model": "mimo-v2.6-pro", "input": "Hello"}}
{"custom_id": "request-2", "method": "POST", "url": "/v1/responses", "body": {"model": "mimo-v2.6-flash", "input": "please introduce yourself"}}
```

**Anthropic | messages,** [**download sample file**](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/others/input-claude-update.jsonl)

```json
{"custom_id": "request-1", "method": "POST", "url": "/anthropic/v1/messages", "body": {"model": "mimo-v2.6-pro", "messages": [{"role": "user", "content": [{"type": "text", "text": "Hello"}]}]}}
{"custom_id": "request-2", "method": "POST", "url": "/anthropic/v1/messages", "body": {"model": "mimo-v2.6-flash", "messages": [{"role": "user", "content": [{"type": "text", "text": "please introduce yourself"}]}]}}
```

#### File Specification Requirements

- **Basic file requirements**

Default maximum file size is 128 MB. A single file may only contain requests for one batch inference endpoint.

- **Field rules**

   - Every request must include a `custom_id` field, **a string that is unique within the file**, used to map each request to its corresponding result.

   - Each request is sent and returns its result independently. If multiple requests share the same prompt, include the same prompt in each request.

   - The `body` field of each request must be consistent with the request body of the underlying model invocation API and must be a valid JSON Object.

### Step 2: Create a Batch Inference Job

1. On the [Batch Inference](https://mimo.mi.com/platform/console/batch) page , click **Create Batch Inference Job**.

2. On the create job page, upload your JSONL file, fill in a **job description**, and set the **maximum wait time** (1–14 days).

> **When using batch inference via the console, only the OpenAI | completions file format is currently supported for upload. Using the API is more flexible and supports all 3 file formats.** 
>
> - OpenAI | completions
>
> - OpenAI | responses
>
> - Anthropic | messages

1. When finished, click **Create**.

### Step 3: Manage Jobs

1. **View**:

   - On the job list page, view the **progress** (processed requests / total requests) and **status** of each job. Or enter the job detail page for more information.

   - Search by job description or ID to quickly locate a target job.

2. **Manage**:

   - Cancel: Jobs in the "In Progress" state can be cancelled from the **Actions** column.

   - Troubleshoot errors: "Failed" jobs allow you to download the error file for details. File downloads are available from both the job list Actions column and the job detail page.

### Step 4: Download Results

The system retains your data for only 30 days. Please download and back up your data promptly. After expiry, files are automatically deleted and cannot be recovered.

After a job completes, files can be downloaded from the job list Actions column and the job detail page:

- **Success file**: records all successful requests and their `response` results.

- **Error file (if any)** : records all failed requests and their `error` details.

Both files include the `custom_id` field, used to match against your original input data, associate results, or locate errors.

### Step 5: View Usage Statistics (Optional)

On the [Billing Details](https://mimo.mi.com/platform/console/usage) page, filter and view usage statistics for batch inference.

**View data overview**: **Select a time range**, set **Inference Type** to **Batch Inference**, select an **API Key**, and view the batch inference model invocation overview.

> - Jobs created via the API: use the API Key you created; select that Key to view usage
>
> - Jobs created via the console: attached to the platform's default API Key by default; no need to use your own API Key; select **Other** to view usage

## API Reference

### Step 1: Upload the Job File to the File Service

You can use Curl to upload the job file to the file service's bucket. The gateway platform will subsequently read the request information from the file for batch inference.

**Request example**

API Key format for batch inference: sk-xxxxx. Go to [API Keys](https://mimo.mi.com/platform/console/api-keys) to create an API Key.

```json
curl https://batch-api-${region}.xiaomimimo.com/v1/files \
-H "Authorization: Bearer $ARK_API_KEY" \
-F 'purpose=batch' \ 
-F 'file=@/Users/doc/demo.jsonl' \     # file path
```

**Request parameters**

- purpose — Upload file category

   - batch (batch inference file)

- file=@ — Local path of the file to upload

The default file expiration time is currently 30 days

**Sample request response**

```json
{
    "id": "file-8a761b15a195",
    "object": "file",
    "purpose": "batch",
    "filename": "input.jsonl",
    "bytes": 327,
    "status": "active",
    "error": null,
    "metadata": null,
    "mime_type": "application/jsonl",
    "created_at": 1780034477,
    "expire_at": 1780038877,
    "preprocess_configs": null
}
```

<table>

<thead>
<tr>
<th>Field</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>id</td>
<td>Unique file identifier, formatted as `file-` + UUID prefix</td>
</tr>
<tr>
<td>object</td>
<td>Object type; fixed value `"file"`, indicating this is a file resource</td>
</tr>
<tr>
<td>purpose</td>
<td>File category. `"batch"` indicates use for batch processing</td>
</tr>
<tr>
<td>filename</td>
<td>Original file name</td>
</tr>
<tr>
<td>bytes</td>
<td>File size in **bytes**</td>
</tr>
<tr>
<td>status</td>
<td>File status. `"active"` means the file is available; other possible values include `"pending"` (processing) and `"error"` (failed)</td>
</tr>
<tr>
<td>error</td>
<td>Error message; null when there is no error; contains the specific error description on failure</td>
</tr>
<tr>
<td>metadata</td>
<td>Custom metadata — user-supplied key-value pairs; not currently used</td>
</tr>
<tr>
<td>mime_type</td>
<td>MIME type</td>
</tr>
<tr>
<td>created_at</td>
<td>Creation time, Unix timestamp (seconds)</td>
</tr>
<tr>
<td>expire_at</td>
<td>Expiration time, Unix timestamp. The file may be automatically cleaned up after expiry</td>
</tr>
</tbody>
</table>

### Step 2: Create a Batch Inference Job

Custom job timeout is supported, ranging from 1 to 14 days

**Request example**

```bash
curl -X POST https://batch-api-${region}.xiaomimimo.com/v1/batches \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "input_file_id": "$FILE_ID",
    "endpoint": "/v1/chat/completions",
    "completion_window": "24h",
    "name": "test"
  }'
```

**Response example**

```json
{
  "id": "batch_c089f12dde664f07aeadd8c7",
  "object": "batch",
  "endpoint": "/v1/chat/completions",
  "errors": null,
  "input_file_id": "file-0f4add6a5001",
  "completion_window": "24h",
  "status": "validating",
  "output_file_id": null,
  "error_file_id": null,
  "created_at": 1711402400,
  "in_progress_at": null,
  "expires_at": 1711488800,
  "finalizing_at": null,
  "completed_at": null,
  "failed_at": null,
  "expired_at": null,
  "cancelling_at": null,
  "cancelled_at": null,
  "request_counts": { "total": 0, "completed": 0, "failed": 0 }
}
```

<table>

<thead>
<tr>
<th>**Field**</th>
<th>**Type**</th>
<th>**Description**</th>
</tr>
</thead>
<tbody>
<tr>
<td>id</td>
<td>string</td>
<td>Unique Batch Job identifier, formatted as `batch_` + random ID</td>
</tr>
<tr>
<td>object</td>
<td>string</td>
<td>Object type, fixed as `"batch"`</td>
</tr>
<tr>
<td>endpoint</td>
<td>string</td>
<td>API endpoint for this batch call, e.g. `/v1/chat/completions`</td>
</tr>
<tr>
<td>errors</td>
<td>object/null</td>
<td>Error message; null when there is no error</td>
</tr>
<tr>
<td>input_file_id</td>
<td>string</td>
<td>Input file ID, pointing to the uploaded `.jsonl` file</td>
</tr>
<tr>
<td>completion_window</td>
<td>string</td>
<td>Completion window; currently fixed at `"24h"`. Becomes `expired` on timeout</td>
</tr>
<tr>
<td>status</td>
<td>string</td>
<td>Current status (9 possible values — see the previous message)</td>
</tr>
<tr>
<td>output_file_id</td>
<td>string/null</td>
<td>Output file ID; populated only after completion; can be used to download results</td>
</tr>
<tr>
<td>error_file_id</td>
<td>string/null</td>
<td>Error file ID; populated only when there are failed requests; records the reason for each failure</td>
</tr>
<tr>
<td>created_at</td>
<td>int</td>
<td>Creation time (Unix timestamp, seconds)</td>
</tr>
<tr>
<td>in_progress_at</td>
<td>int/null</td>
<td>Time the job entered processing; null when processing has not started</td>
</tr>
<tr>
<td>expires_at</td>
<td>int</td>
<td>Expiration time, i.e. `created_at + completion_window`</td>
</tr>
<tr>
<td>finalizing_at</td>
<td>int/null</td>
<td>Time the job entered the finalizing stage</td>
</tr>
<tr>
<td>completed_at</td>
<td>int/null</td>
<td>Completion time; populated only in the `completed` state</td>
</tr>
<tr>
<td>failed_at</td>
<td>int/null</td>
<td>Failure time; populated only in the `failed` state</td>
</tr>
<tr>
<td>expired_at</td>
<td>int/null</td>
<td>Expiration time; populated only in the `expired` state</td>
</tr>
<tr>
<td>cancelling_at</td>
<td>int/null</td>
<td>Time the cancellation was initiated</td>
</tr>
<tr>
<td>cancelled_at</td>
<td>int/null</td>
<td>Time the cancellation completed; populated only in the `cancelled` state</td>
</tr>
<tr>
<td>request_counts</td>
<td>object</td>
<td>Request counter</td>
</tr>
<tr>
<td>request_counts.total</td>
<td>int</td>
<td>Total number of requests</td>
</tr>
<tr>
<td>request_counts.completed</td>
<td>int</td>
<td>Number of completed requests</td>
</tr>
<tr>
<td>request_counts.failed</td>
<td>int</td>
<td>Number of failed requests</td>
</tr>
</tbody>
</table>

### Step 3: Query Batch Inference Job Status

**Request example**

```bash
curl https://batch-api-${region}.xiaomimimo.com/v1/batches/$BATCH_ID \
  -H "Authorization: Bearer $ARK_API_KEY"
```

Batch inference job statuses and their descriptions:

<table>

<thead>
<tr>
<th>Status</th>
<th>Status code</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>Initializing</td>
<td>validating</td>
<td>The job is initializing.</td>
</tr>
<tr>
<td>Running</td>
<td>in_progress</td>
<td>The job is running.</td>
</tr>
<tr>
<td>Completed</td>
<td>completed</td>
<td>The job has fully completed.</td>
</tr>
<tr>
<td>Failed</td>
<td>failed</td>
<td>Job execution failed, possibly due to timeout or other reasons.</td>
</tr>
<tr>
<td>Cancelling</td>
<td>cancelling</td>
<td>The user is actively cancelling the job</td>
</tr>
<tr>
<td>Cancelled</td>
<td>cancelled</td>
<td>The user's cancellation succeeded; the job has been terminated</td>
</tr>
</tbody>
</table>

### Step 4: Download Batch Inference Job Results

#### Success file (output_file)

One result object per line, mapped to the input via `custom_id`:

```bash
{"id":"batch_req_xxx","custom_id":"request-1","response":{"status_code":200,"body":{"id":"chatcmpl-xxx","choices":[{"message":{"content":"Hello!"}}]}},"error":null}
{"id":"batch_req_yyy","custom_id":"request-2","response":{"status_code":200,"body":{"id":"chatcmpl-yyy","choices":[{"message":{"content":"World!"}}]}},"error":null}
```

#### Error file (error_file)

Generated only when there are failed requests:

```bash
{"id":"batch_req_zzz","custom_id":"request-3","response":null,"error":{"code":"inference_failed","message":"400 Bad Request"}}
```

**The input** `**custom_id**` **appears verbatim in the output**, used to align inputs with outputs.

After the batch inference job finishes running, you can download the result files via curl. The result files fall into 2 categories:

**Download the output file**

```bash
curl https://batch-api-${region}.xiaomimimo.com/v1/files/${result_file_id}/content \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -o output.jsonl
```

Output file format (JSONL, one result per line):

```json
{"id":"f7ed2","custom_id":"request-1","response":{"status_code":200,"body":{"id":"chatcmpl-xxx","choices":[{"message":{"content":"Hello!"}}]}},"error":null}
{"id":"a3b21","custom_id":"request-2","response":{"status_code":200,"body":{"id":"chatcmpl-yyy","choices":[{"message":{"content":"World!"}}]}},"error":null}
```

**Download the error file**

If there are failed requests, `error_file_id` is not empty:

```bash
curl https://batch-api-${region}.xiaomimimo.com/v1/files/${error_file_id}/content \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -o errors.jsonl
```

Error file format:

```json
{"id":"db7da","custom_id":"request-3","response":null,"error":{"code":"inference_failed","message":"400 Bad Request"}}
```

### Other API Examples

#### Cancel a Batch Inference Job

**Request example**

```bash
curl -X POST https://batch-api-${region}.xiaomimimo.com/v1/batches/batch_c089f12dde664f07aeadd8c7/cancel \
  -H "Authorization: Bearer YOUR_API_KEY"
```

**Response example**

```json
{
  "id": "batch_c089f12dde664f07aeadd8c7",
  "object": "batch",
  "endpoint": "/v1/chat/completions",
  "errors": null,
  "input_file_id": "file-0f4add6a5001",
  "completion_window": "24h",
  "status": "cancelling",
  "output_file_id": null,
  "error_file_id": null,
  "created_at": 1711402400,
  "in_progress_at": 1711402410,
  "expires_at": 1711488800,
  "finalizing_at": null,
  "completed_at": null,
  "failed_at": null,
  "expired_at": null,
  "cancelling_at": 1711402600,
  "cancelled_at": null,
  "request_counts": { "total": 2, "completed": 1, "failed": 0 }
}
```

Cancellation is an asynchronous operation; the returned status is `cancelling`. On subsequent queries the status becomes `cancelled`, at which point `output_file_id` and `error_file_id` are not null (the portion already completed generates an output file).

#### Delete Batch Inference Task

#### Request Example

```bash
curl -X DELETE \
  "https://batch-api-${region}.xiaomimimo.com/v1/batches/batch_01H8abc123..." \
  -H "Authorization: Bearer YOUR_API_KEY"
```

#### Response Example

```bash
HTTP Status 204 No Content
Response Body: None
```

**Only the following terminal states can be deleted:** 

- `completed`, `failed`, `expired`, `cancelled`

Non-terminal states (such as `created` / `validating` / `in_progress` / `cancelling`) **cannot be deleted**. If the task is still running, please call the cancellation API first.

#### OpenAI SDK Compatibility

Batch Inference (Batch API) is OpenAI-protocol compatible and can be used directly with the OpenAI Python SDK:

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-mimo-api-key",
    base_url="https://batch-api-${region}.xiaomimimo.com/v1"
)

# Upload the file
file = client.files.create(
    file=open("input.jsonl", "rb"),
    purpose="batch"
)

# Create the batch
batch = client.batches.create(
    input_file_id=file.id,
    endpoint="/v1/chat/completions",
    completion_window="24h"
)

# Query status
batch = client.batches.retrieve(batch.id)
print(f"Status: {batch.status}")
print(f"Completed: {batch.request_counts.completed}/{batch.request_counts.total}")

# Download results
if batch.output_file_id:
    result = client.files.content(batch.output_file_id)
    with open("output.jsonl", "wb") as f:
        f.write(result.content)
```

## FAQ

### Why doesn't the job start immediately after submission?

Batch Inference (Batch API) uses an **off-peak scheduling** strategy: the system schedules jobs automatically based on online resource availability, with no manual intervention required. When resources are tight, job startup and execution may be delayed.

### How do I retry a failed job?

Batch Inference (Batch API) currently does **not support in-job retry or resume**. If a job fails, you need to:

1. Download the error file;

2. Review the failure reasons in the error file;

3. Create a new job and resubmit.

### What should I do if the job is partially successful?

1. If some requests in your job succeeded and others failed, the **success file** contains all successful request results, and the **error file** contains the failed requests and their error reasons. Successfully completed requests are billed normally.

2. You can download the error file, review the failure reasons, and create a new job to resubmit.

### What happens if my balance is insufficient?

1. Balance is 0 at job creation: you can still browse and go through the job creation flow; the job creation will fail

2. Balance becomes insufficient while the job is running: the job fails. The portion already completed generates a success file and is billed normally; the portion not executed generates a failure file and is not charged

### Can I use it without real-name verification?

**No.**  Real-name verification must be completed before using Batch Inference (Batch API). Unverified users who visit the batch inference page will see a guide page and be redirected to the real-name verification page.

### Is streaming output supported?

**No.**  Batch scenarios are asynchronous processing and do not apply to the streaming protocol.

### Is Token Plan deduction supported?

**No.**  Batch Inference (Batch API) only deducts from your account's cash balance based on actual token usage and is not interchangeable with Token Plan package quotas.

### How long are result files retained?

Input files and result files are retained for **30 days by default** and are automatically cleaned up after expiry. Please download them promptly.

### How are completed, failed, and cancelled jobs billed?

- Only successful requests are billed. Requests that fail during file parsing or job execution **incur no charges**

- **Requests successfully completed before cancellation are billed normally**
