# SQL Server connection setup

This milestone follows the tutorial's database connection configuration. No SQL Server instance has been provisioned yet.

## Prepare local configuration (PowerShell)

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

- `SQL_SERVER_HOST`: the host running SQL Server. `127.0.0.1` means the local computer; for a remote deployment use your own authorized database endpoint.
- `SQL_SERVER_PORT`: TCP port used by SQL Server. `1433` is the usual default for a default instance; change it if your instance uses a different port.

Keep `.env` private and never commit credentials. `.env.example` is a public template, not a working database connection. Do not expose SQL Server port 1433 to the entire internet; restrict access to trusted application hosts or use private networking. Add authentication and encryption settings when the database is created.

The next milestone is to choose a SQL Server environment and verify that we can connect to it before importing the CSV.
