"""English templates for every error message; str.format fills them in."""

LINE_ERROR = "line {number}: {error}"
BLOCK_ERROR = "lines {number}-{end}: {error}"
COMMAND_ERROR = "{command}: {error}"

UNWRAPPED = "serializers must be scalar/group/array/raw/each: {commands} are unwrapped — write scalar(Settings), not Settings"
COMMAND_HYPHEN = (
    "commands must not contain '-': {commands} — a command name keys the result directly, so use '_' (for example 'ad_hoc'); "
    "'-' only normalizes in fields"
)
SCALAR_FIELDS = (
    "scalar command {command!r} takes exactly 2 fields, grammar has {fields} — grammar must be '{command} <key> <value>'; "
    "more fields needs group or array"
)
GROUP_FIELDS = (
    "group command {command!r} takes at least 2 fields, grammar has {fields} — add row fields after the group key: "
    "'{command} <name> <field>...'"
)
ARRAY_FIELDS = "array command {command!r} takes at least 1 field, grammar has none — add '<field>'s to its grammar line"
NOT_IN_GRAMMAR = (
    "commands not in grammar: {commands} — add a grammar line starting with each, pass a value from outside the file in ctx, "
    "or remove them from serializers"
)
CTX_OVERLAP = "ctx and serializers both name {commands} — a ctx value is never parsed, so drop it from one"
KEY_COLLISION = "{command} grammar: {tokens} normalize to the same key {key!r} — rename the option or the positional"

NO_SERIALIZER = "no serializer for {command!r} — add a {command!r} entry to serializers or delete the line"
UNSET_VARIABLE = "${{{name}}} has no value — add {name!r} to variables or write a default: ${{{name}:-default}}"
DEFINE_ARITY = "{define} takes a name and one value, got {tokens!r} — quote a value with spaces: {define} NAME 'a b'"
DEFINE_NAME = "{define} name {name!r} is not a variable name — use letters, digits and _, not starting with a digit"
DEFINE_REDEFINED = "{name!r} is already defined above — rename one or delete this line"
DEFINE_SHADOWS = "{name!r} is already in variables — rename it so ${{{name}}} means one thing"
DITTO_NOTHING_ABOVE = "'.' repeats the token in this position from the previous line, which has none — type the token out"
UNKNOWN_COMMAND = "unknown command {command!r} — no grammar line starts with it; grammar has {commands}"
NO_MATCH = "{command} {tokens!r} does not match — {detail}"
AMBIGUOUS_MATCH = "{command} {tokens!r} matches more than one grammar line"
UNKNOWN_OPTION = "{command} {tokens!r}: unknown option '--{option}'"
OPTION_NO_VALUE = "{command} {tokens!r}: option '--{option}' takes no value"
OPTION_NEEDS_VALUE = "{command} {tokens!r}: option '--{option}' requires a value"
DUPLICATE_OPTION = "{command} {tokens!r}: '--{option}' given more than once"
INVALID_GRAMMAR = "invalid grammar for command {command!r}: {error}"

DUPLICATE_KEY = "duplicate {command} {key!r} — delete this line or change its key"
