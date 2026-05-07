# Component: ProfileEditComponent

Generated from `frontend/src/app/components/profile-edit/profile-edit.component.ts`.

## Source

- Path: `frontend/src/app/components/profile-edit/profile-edit.component.ts`

## Angular Component

- `class`: `ProfileEditComponent`
- `selector`: `'app-profile-edit'`
- `standalone`: `true`
- `templateUrl`: `'./profile-edit.component.html'`
- `imports`: `[CommonModule`

## Methods

- `cancel(): void`
- `constructor(private profilService: ProfilService, public authService: AuthService, private toastService: ToastService, private http: HttpClient)`
- `createEmptyProfile(freelancerId: number): void`
- `if(!profil || !profil.idProfil)`
- `if(!this.authService.isFreelancer(): )`
- `if(!userId)`
- `if(data.photo)`
- `if(err.status === 404)`
- `if(file)`
- `if(this.photo)`
- `loadProfile(freelancerId: number): void`
- `ngOnInit(): void`
- `onPhotoSelected(event: any): void`
- `saveProfile(): void`
- `saveProfileData(profilId: number, photoUrl?: string): void`
