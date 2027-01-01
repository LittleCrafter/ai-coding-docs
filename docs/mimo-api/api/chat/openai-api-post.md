# OpenAI Chat Completions API Compatibility

Please refer to [Speech Synthesis (MiMo-TTS Series) - OpenAI API Compatibility](../audio/tts-post.md) for the protocol documentation of the MiMo-TTS series models.

## Request Address

```bash
https://api.xiaomimimo.com/v1/chat/completions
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

## Request body 

## Chat response object (non-streaming output) 

## Chat response chunk object (streaming output)
