# post /v1/charges

Creates a charge for a payment intent. Please call this endpoint after the
payment intent is confirmed.

## Parameters

`amount` is the amount in the smallest currency unit, e.g. cents for EUR.
`currency` is a three-letter ISO code, i.e. `eur`.

Please send an idempotency key if the request can be retried.

## Response

Returns the charge object, etc. See the object reference for field meanings.
