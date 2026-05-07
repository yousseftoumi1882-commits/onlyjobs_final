# Component: FreelancerCardComponent

Generated from `frontend/src/app/components/freelancer-card/freelancer-card.component.ts`.

## Source

- Path: `frontend/src/app/components/freelancer-card/freelancer-card.component.ts`

## Angular Component

- `class`: `FreelancerCardComponent`
- `selector`: `'app-freelancer-card'`
- `standalone`: `true`
- `templateUrl`: `'./freelancer-card.component.html'`
- `imports`: `[CommonModule`

## Methods

- `constructor(public authService: AuthService, private freelancerService: FreelancerService, private toastService: ToastService)`
- `getStarClass(star: number): string`
- `if(!photo)`
- `if(!this.authService.isClient(): )`
- `if(!this.authService.isLoggedIn(): )`
- `if(freelancerId === this.freelancer(): .id)`
- `if(photo.startsWith('/'): )`
- `if(photo.startsWith('data:'): )`
- `if(photo.startsWith('http://'): || photo.startsWith('https://'))`
- `if(photo.startsWith('uploads/'): )`
- `if(star <= Math.floor(avg): )`
- `loadAverageRating(): void`
- `ngOnInit(): void`
- `onImgError(event: Event): void`
- `onRate(): void`
- `onReport(): void`
- `onViewDetail(): void`
- `photoUrl(): string`
