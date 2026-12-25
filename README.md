# webhooks

Signs the messages that a Foundation program sends to others, and checks the ones that it gets.

- `Check` reads the headers of [Standard Webhooks](https://www.standardwebhooks.com), which Svix and many
  others send. `Sign` makes them. `NewSecret` draws a secret and `ParseSecret` reads one.
- `CheckGitHub`, `CheckStripe` and `CheckSlack` read the headers of these services.
- `New` makes a `Signer` of a secret. `AddOld` keeps taking messages with a former one, and `Allow` sets how
  many seconds a message may be off, which are 300 at first.
- A `Refusal` tells whether a message is `Unreadable`, has the `WrongTime` or the `WrongSignature`.

Check the bytes of the body as they came, before anything reads them. A message can be sent twice within
the time that is allowed, so remember its identifier when that matters.

## Use

```
dependency webhooks ^0.1.0 registry foundation
dependency octets ^0.1.0 registry foundation
```

```foundation
import octets
import std.bytes
import webhooks

fn isFromGitHub(secret String, signature String, body bytes.Bytes) bool {
    const signer = webhooks.New(octets.FromText(secret))
    match signer.CheckGitHub(signature, body) {
        Ok: true
        Err(refusal): false
    }
}
```

The tests hold the examples that Standard Webhooks and GitHub publish. `gen/main.py` makes the others with
the Python library.

## License

MIT OR Apache-2.0.
