# parallel lanes

Split work when each owner can finish against an agreed interface without waiting for another worker's changes. Two names for adjacent tasks do not establish independence.

1. Freeze the interface and baseline. Record each lane's write set, deliverable, local check and owner. Give shared schema, generated files and lockfiles one owner.
2. Dispatch independent lanes together. A worker who needs to cross a boundary reports the exact interface or path needed and pauses that part.
3. Inspect each change, integrate in dependency order, and run one end-to-end check across the seam. If the seam changes during work, recheck both sides before accepting either.

**worker brief**

> implement [deliverable] from [baseline]. own [paths]. assume [interface]. run [local check]. report changed paths, result, and interface questions. leave [shared files] to the coordinator.

Example: a CSV reader and JSON writer can work in parallel once both agree that records contain an integer amount in cents. Integrate by piping a known CSV fixture through both and comparing the entire JSON result. If the data model itself is still being designed, settle it first.
