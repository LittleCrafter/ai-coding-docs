# OpenAI Responses API Compatibility

MiMo provides a calling interface compatible with the OpenAI Responses API format. This document covers request parameters, response schemas and code examples.

**Compatibility Notes & Limitations:** 

This interface aligns with the OpenAI Responses API specification to facilitate quick integration for developers. Only the parameters documented here will be processed normally; undefined parameters will be filtered out and may cause request errors. See below for specific behavioral differences.

- **Incompatible parameters**: Fields such as `background`, `previous_response_id`, and `context_management` are not currently supported. Carrying these parameters in a request will be ignored or trigger an error.

- **Reasoning level control**: `reasoning.effort` controls model reasoning. `none` disables thinking; Every other level enables thinking with identical behavior — The reasoning intensity is not differentiated at this stage. 

## Request Address

```bash
https://api.xiaomimimo.com/v1/responses
```

## Request Headers

The API supports the following two authentication methods. Please choose one and add it to the request headers:

**API Key Authentication**

```json
api-key: $MIMO_API_KEY
Content-Type: application/json
```

**Bearer Authentication**

```json
Authorization: Bearer $MIMO_API_KEY
Content-Type: application/json
```

## Request Body

## Response Object (non-streaming output) 

## Response chunk object (streaming output) 

When you create a Response with `stream` set to `true`, the server will emit server-sent events to the client as the Response is generated.

### response.created

> An event that is emitted when a response is created.

### response.in_progress

> Emitted when the response is in progress.

### response.completed

> Emitted when the model response is complete.

### response.incomplete

> An event that is emitted when a response finishes as incomplete.

### response.output_item.added

> Emitted when a new output item is added.

### response.output_item.done

> Emitted when an output item is marked done. 

### response.content_part.added

> Emitted when a new content part is added.

### response.content_part.done

> Emitted when a content part is done.

### response.output_text.delta

> Emitted when there is an additional text delta.

### response.output_text.done

> Emitted when text content is finalized.

### response.function_call_arguments.delta

> Emitted when there is a partial function-call arguments delta.

### response.function_call_arguments.done

> Emitted when function-call arguments are finalized.

### response.reasoning_text.delta

> Emitted when a delta is added to a reasoning text.

### response.reasoning_text.done

> Emitted when a reasoning text is completed.

### response.custom_tool_call_input.delta

> Event representing a delta (partial update) to the input of a custom tool call.

### response.custom_tool_call_input.done

> Event indicating that input for a custom tool call is complete.
