# Threat model: {tm.name}

{tm.description}

## Assumptions
{tm.assumptions:repeat:- {{item}}
}

## Data flows

| Name | From | To |
|---|---|---|
{dataflows:repeat:| {{item.name}} | {{item.source.name}} | {{item.sink.name}} |
}

## Threats found

| ID | Threat | Target | Severity |
|---|---|---|---|
{findings:repeat:| {{item:call:getThreatId}} | {{item:call:getFindingDescription}} | {{item:call:getFindingTarget}} | {{item:call:getFindingSeverity}} |
}
