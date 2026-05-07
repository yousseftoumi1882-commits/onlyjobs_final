# Component: AdminModerationComponent

Generated from `frontend/src/app/components/admin-moderation/admin-moderation.component.ts`.

## Source

- Path: `frontend/src/app/components/admin-moderation/admin-moderation.component.ts`

## Angular Component

- `class`: `AdminModerationComponent`
- `selector`: `'app-admin-moderation'`
- `standalone`: `true`
- `imports`: `[CommonModule]`

## Methods

- `acceptAnnonce(a: PendingAnnonce): void`
- `acceptProfil(p: PendingProfil): void`
- `constructor(private moderationService: ModerationService, private annonceService: AnnonceService, private toastService: ToastService)`
- `getImageUrl(path: string | undefined): string`
- `markReportTreated(r: Report): void`
- `ngOnInit(): void`
- `pendingReportsCount(): number`
- `refresh(): void`
- `rejectAnnonce(a: PendingAnnonce): void`
- `rejectProfil(p: PendingProfil): void`
- `rejectReport(r: Report): void`
