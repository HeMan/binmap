Changelog
=========

What changed in each binmap release. Earlier releases are listed as
`tags on GitHub <https://github.com/HeMan/binmap/tags>`_.

2.0.0 (unreleased)
------------------

binmap 2.0 checks every value as soon as it's assigned, and rejects values that
1.x accepted, cut short or only failed on later. It raises its own exceptions,
works with type checkers and editors, and supports Python 3.11 to 3.15.

Upgrading from 1.2.1
~~~~~~~~~~~~~~~~~~~~

**Python 3.11 or newer is required.** Python 3.8, 3.9 and 3.10 are no longer
supported; pip keeps installing 1.2.1 there. 1.2.1 itself fails on Python 3.14
and newer.

**Values are checked when they're assigned**: in the constructor, by assignment
and while parsing. A value that's rejected leaves the field unchanged. These
values raise now:

- A number that doesn't fit the field with the class's byte order, such as
  ``2**40`` in a ``long`` field. 1.x checked against the native size, so the
  error only came from ``bytes()``.
- Anything but ``True``, ``False``, ``0`` or ``1`` in a ``boolean`` field. 1.x
  packed the truth value of anything.
- A ``string`` or ``pascalstring`` value longer than the field holds. 1.x cut it
  short silently; slice the value yourself if you relied on that. A default
  that's too long now fails when the class is defined.
- An attribute that isn't a field, such as a misspelled one. 1.x added it, and
  ``bytes()`` then failed with ``KeyError``. Properties still work.
- A float in an enum field, or a name that isn't one of the enum's members.
- A ``byteorder`` other than ``"@"``, ``"="``, ``"<"``, ``">"`` or ``"!"``,
  when the class is defined.

**binmap raises its own exceptions.** Each derives from ``BinmapError`` and from
the built-in exceptions binmap raised before:

- ``BinmapValueError``, also a ``ValueError`` and a ``struct.error``: a value
  that doesn't fit its field, or data that doesn't match the class.
- ``BinmapTypeError``, also a ``TypeError`` and a ``struct.error``: a value of
  the wrong type, or a class definition binmap can't use.
- ``BinmapAttributeError``, also an ``AttributeError``: an attribute that isn't
  a field, setting a constant, autolength or calculated field, or reading
  padding.

.. code-block:: python

   >>> from binmap import BinmapDataclass, BinmapError
   >>> from binmap.types import unsignedchar
   >>> class Reading(BinmapDataclass):
   ...     hum: unsignedchar = 0
   ...
   >>> try:
   ...     Reading(hum=300)
   ... except BinmapError as error:
   ...     print(type(error).__name__)
   ...
   BinmapValueError

Code that catches ``struct.error``, ``ValueError``, ``TypeError`` or
``AttributeError`` keeps working, except in three cases:

- An enum name that isn't a member raised ``KeyError``. It now raises
  ``BinmapValueError``.
- A field type binmap can't pack raised ``KeyError`` when the class was defined.
  It now raises ``BinmapTypeError``.
- Two ``calculatedfield(last=True)`` fields in one class raised ``ValueError``.
  They now raise ``BinmapTypeError``.

The messages are new as well: they name the field and the values involved.
Update code that compares message text.

**A pascalstring without a default starts empty.** 1.x gave it ``length`` zero
bytes, cut to ``length - 1`` when packed, so packed records differ. To keep the
bytes 1.x produced, give that default:

.. code-block:: python

   >>> from binmap import BinmapDataclass, stringfield
   >>> from binmap.types import pascalstring
   >>> class Name(BinmapDataclass):
   ...     name: pascalstring = stringfield(4)
   ...
   >>> bytes(Name())
   b'\x00\x00\x00\x00'
   >>> class OldName(BinmapDataclass):
   ...     name: pascalstring = stringfield(4, default=b"\x00\x00\x00")
   ...
   >>> bytes(OldName())
   b'\x03\x00\x00\x00'

**The types in binmap.types are Annotated aliases instead of NewType objects.**
Type checkers now accept ``temp: unsignedchar = 0``. At runtime, calling a type
converts to its Python type, so ``double(1)`` returns ``1.0``, where 1.x
returned ``1``. ``char`` is now typed as ``bytes``, which is what it holds; 1.x
typed it as ``int``.

**binmap.datatypemapping is gone.** binmap now reads a field's format from the
``StructCode`` in its type, which also lets you define your own types, such as
``Annotated[int, StructCode("H")]``.

Added
~~~~~

- The exceptions ``BinmapError``, ``BinmapValueError``, ``BinmapTypeError`` and
  ``BinmapAttributeError``.
- Support for type checkers and editors. binmap ships ``py.typed``, and mypy,
  pyright and VS Code's Pylance know each record class's constructor and field
  types. The field functions are typed as the value their field holds, so
  ``name: string = stringfield(8)`` type-checks.
- ``binmap.types.StructCode``, for defining your own types.
- ``bytes`` as a field type, used with ``stringfield()`` like ``string``.
- Support for Python 3.14 and 3.15.
- An `Agent Skill <https://agentskills.io/>`_ that teaches AI coding assistants
  to use binmap: ``npx skills add HeMan/binmap``.
- Docstrings with examples for the ``binmap`` module and ``BinmapDataclass``,
  which ``help()`` and editors show.

Fixed
~~~~~

- Setting an enum field to a member's name stores the member. 1.x stored the
  name, and ``bytes()`` failed.
- ``dataclasses.asdict()``, ``astuple()``, ``replace()`` and ``==`` work on
  classes with padding. They leave padding out, so records that differ only in
  their padding bytes compare equal.
- Parsing is all-or-nothing: if the data is rejected, the instance keeps its
  previous values.
- A calculated field is checked against parsed data after all other fields are
  set, so its function can read fields that come after it.
- Installing binmap no longer installs a top-level ``tests`` package.
- The documentation on Read the Docs is current again, and covers string fields.
