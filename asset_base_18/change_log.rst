
V18.0.0.1 (09-JUL-2025) ***$@g@r***
===================================================
created new app


V18.0.0.1 -----> 18.0.0.2(11-JUL-2025) ***$@g@r***
===================================================
added validation error

===================================================
[FIX] Asset Code Creation – Validation Improvement

Version: V18.0.0.4
Previous Version: V18.0.0.3
Date: 27-Nov-2025
Author: Anke

Issue

Previously, when creating an Asset, the system attempted to generate an asset code using the sequence defined on the asset group.
If the asset group record existed but the sequence was not mapped, the method attempted to access the sequence field and threw an unexpected error.

Resolution

Added a validation check to ensure y_asset_group_seq exists before applying next_by_id().
If the sequence is missing, a user-friendly ValidationError is raised.

Impact

Prevents unexpected crashes during asset creation.
Ensures consistent validation and user guidance.
No change in functional flow when sequence exists.

===================================================
[IMP] Asset Code Handling – Create & Update Logic Improved

Version: V18.0.0.5
Previous Version: V18.0.0.4
Date: 27-Nov-2025
Author: Anke

Issue

Previously, asset code generation was only handled during creation (create()), and the write() method did not update y_asset_code when the asset group was modified.

As a result:

If the asset group changed later, the asset code remained outdated.
Missing sequence configurations caused system errors without meaningful guidance.

Resolution

Added validation to ensure that y_asset_group_seq exists before generating the next sequence.
Implemented logic in the write() method to regenerate y_asset_code when asset_group_id is updated.
Added chatter notification to track asset code updates.

Impact

✔ Prevents system crashes caused by missing sequence configuration
✔ Maintains accurate and consistent asset codes when asset group changes
✔ Provides better traceability through automatic chatter messages
✔ No functional disruption for existing processes; backward compatible
