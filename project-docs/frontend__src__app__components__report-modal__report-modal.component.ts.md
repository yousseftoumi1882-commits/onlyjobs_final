# Component: ReportModalComponent

Generated from `frontend/src/app/components/report-modal/report-modal.component.ts`.

## Source

- Path: `frontend/src/app/components/report-modal/report-modal.component.ts`

## Angular Component

- `class`: `ReportModalComponent`
- `selector`: `'app-report-modal'`
- `standalone`: `true`
- `templateUrl`: `'./report-modal.component.html'`
- `imports`: `[FormsModule`

## Methods

- `constructor(private freelancerService: FreelancerService, private authService: AuthService, private toastService: ToastService)`
- `if(!reason)`
- `if(!user || (!freelancerId && !clientId): || (freelancerId && clientId))`
- `if((changes['freelancerId'] || changes['clientId']): && (hasFreelancerTarget || hasClientTarget))`
- `if(modalElement)`
- `if(this.modal)`
- `ngOnChanges(changes: SimpleChanges): void`
- `openModal(): void`
- `resetForm(): void`
