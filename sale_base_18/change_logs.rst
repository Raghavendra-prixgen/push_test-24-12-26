V17.0.1.4 -------> V18.0.0.1(**16/Oct/2024**)***Anke***
=====================================================
Conversion


V18.0.0.1 -------> V18.0.0.2(**14/NOV/2024**)***$@g@r***
=====================================================
added parent_of record rule

18.0.0.2 ----> 18.0.0.3(19-Nov-2024) ***Anke****
================================================
For Parent Company Updated sudo()

18.0.0.2 ----> 18.0.0.3(19-Nov-2024) ***Anke****
================================================
Updated validation

18.0.0.4 ----> 18.0.0.5(06-Jan-2025) ***Anke****
=====================================================
Updated Domain for Partner Fields in sale and invoice

18.0.0.5 ----> 18.0.0.6(08-Aprl-2025) ***@meen****
=====================================================
Fix the bug when adding partial quantity is done in blanket order

18.0.0.6 ----> 18.0.0.7(13-MAY-2025) ***$@g@r****
=====================================================
changed onchange method for blanket order partner

18.0.0.7 ----> 18.0.0.8(02-Jun-2025) ***Anke****
================================================
Removed Duplicate Fields

18.0.0.8 ----> 18.0.0.9(10-Jun-2025) ***Anke****
================================================
Bug fix(Added Delivered Qty grater than zero)

18.0.0.9 ----> 18.0.1.0(13-Jun-2025) ***Anke****
================================================
Added Restriction for once pickings are generated

18.0.1.0 ----> 18.0.1.1(30-Jun-2025) ***Anke****
=================================================================================
Bug Fix(AttributeError: 'sale.order.line' object has no attribute 'qty_received')

18.0.1.1 ----> 18.0.1.2(21-July-2025) ***Navya shree****
=================================================================================
Sequence added in blanket order line level and sale.order line level[sale.order.line]

18.0.1.2(21-July-2025) ***Anke****
==================================
Code Validated

18.0.1.2 ----> 18.0.1.3(29-July-2025) ***Anke****
========================================================
Added Cancel button Validation once the picking are done

18.0.1.3 ----> 18.0.1.4(04-Aug-2025) ***Anke****
================================================
Added Copy fucntion for blanket order

18.0.1.4 ----> 18.0.1.5(04-Aug-2025) ***Anke****
================================================
Added Copy fucntion for blanket order

18.0.1.5 ----> 18.0.1.6(11-Aug-2025) ***Anke****
================================================
Added Validation without lines

18.0.1.6 ----> 18.0.1.7(11-Aug-2025) ***Anke****
================================================
Added Validation without lines

18.0.1.7 ----> 18.0.1.8(19-Aug-2025) ***Anke****
================================================
Added Validation without lines

18.0.1.8 ----> 18.0.1.9(09-Sep-2025) ***Anke****
================================================
Bug fix(Order lines are required to proceed.)

18.0.1.9 ----> 18.0.2.0(05-Nov-2025) ***Anke****
=================================================================================================
## [18.0.2.0] - 2025-11-05 ***Anke***

### ✏️ Update: Label Corrections

**Module:** "sale_base_18"

#### 🔹 Changes
| File | Line | Old Text | Corrected Text |
|------|------|-----------|----------------|
| "models/blanket_order.py" | 34 | Balnket Orders | Blanket Orders |
| "views/blanket_order_view.xml" | 53 | Recompute all prices based on this pricelist | Recompute all prices based on the price list |

#### ✅ Impact
- Fixed spelling and improved phrasing for better readability.  
- Enhanced label clarity in both model and view.  
- No functional or behavioral changes.


==================================================
[IMP] Auto-map Document Type on Sales Quotation Confirmation

Version: V18.0.2.2
Previous Version: V18.0.2.0
Date: 08-Jan-2026
Author: Anke

Description
Enhanced Sales Quotation confirmation to attempt automatic document type mapping before validation. If mapping still fails, a detailed validation error is raised including Document, Vendor, and Company information. This reduces manual intervention and improves usability while keeping the existing confirmation flow intact.

Impact

Improved user experience during confirmation

Reduced confirmation failures due to missing document type

Better error visibility for troubleshooting

==================================================
[IMP] Fix Quantity Duplication in Blanket Orders Using Line-Level Mapping

Version: V18.0.2.4
Previous Version: V18.0.2.3
Date: 19-Feb-2026
Author: Anke

Technical Description

Fixed quantity duplication issue when the same product exists in multiple Blanket Order lines. Added y_blanket_sale_line_id field in sale.order.line to uniquely link Sale Quotation lines with their originating Blanket Order lines.

Updated compute methods (so_quantity, so_qo_quantity, delivered_qty, invoiced_qty, remaining_qty) to use line-level reference instead of only product_id.

Technical Impact

Added field: y_blanket_sale_line_id (Many2one)

Prevents incorrect quantity aggregation

Ensures accurate delivered, invoiced, and remaining quantities

Fully backward compatible with fallback logic

Result

Accurate quantity tracking per Blanket Order line and elimination of duplicate quantity calculations.


==================================================
[IMP] Serial No Logic changed in Sale order line

Version: V18.0.2.5
Previous Version: V18.0.2.4
Date: 24-Mar-2026
Author: Anke

18.0.2.5 ----> 18.0.2.6(05-May-2025) ***Anke****
========================================================
Added Cancel button(list view) Validation once the picking are done

18.0.2.6 ----> 18.0.2.7(18-May-2025) ***Anke****
========================================================
Short Close bug fix