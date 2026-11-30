# GET /v1/charges/{charge}

Retrieves a charge. Send the request with an idempotency key only on writes.

## Parameters

`charge` is the identifier returned by `POST /v1/charges`, for example
`ch_3Nx2`.

## Response

Returns the charge object. See the object reference for field meanings.
