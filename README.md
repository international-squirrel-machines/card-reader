# ISM Card Reader / Punch

This host capture contract advances the read side of [#35](https://github.com/squirelworks/international-squirrel-machines/issues/35). The reference describes a 12-row raw capture with 80 columns by default. Feed mechanism, sensing, controller transport, physical format support, and punching remain open.

Report columns in physical reading order. Within a column, observations follow the row labels `12, 11, 0, 1, …, 9`. Pass `True` for a hole, `False` for a confirmed solid position, and `None` when the reader cannot decide. Send an entire card to the host packer after finding both card boundaries. A partial or extra column is an error.

`capture.py` packs each column into two integer masks. Bit 0 corresponds to the first row label. The known mask identifies positions supported by the sensor, and the hole mask identifies known holes. If a position is unknown, both bits are clear. Downstream character decoders must preserve that distinction before attempting to interpret a card. Character mappings are outside this raw capture interface.

For real transport validation, use a labeled card and deliberately obscure one position. Verify that orientation and column count are correct and that ambiguity survives the export instead of becoming a confirmed solid position.
