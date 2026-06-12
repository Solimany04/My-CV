| **File Variable (Figma)** | **Value** | **Shadcn Equivalent**    | **Reasoning / Notes**                                                                                               |
| ------------------------- | --------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| **`BG.primary`**          | `#FFF9F4` | `--background`           | The main page background.                                                                                           |
| **`text.primary`**        | `#152727` | `--foreground`           | The main text color.                                                                                                |
| **`BG.white`**            | `#FFFFFF` | `--card`                 | Background for cards/panels.                                                                                        |
| **`text.primary`**        | `#152727` | `--card-foreground`      | Text on card backgrounds.                                                                                           |
| **`BG.white`**            | `#FFFFFF` | `--popover`              | Background for modals/popovers.                                                                                     |
| **`text.primary`**        | `#152727` | `--popover-foreground`   | Text on popovers.                                                                                                   |
| **`brand.primary`**       | `#1C3535` | `--primary`              | Your main brand color.                                                                                              |
| **`text.inverse`**        | `#FFFFFF` | `--primary-foreground`   | Text sitting on the primary color.                                                                                  |
| **`brand.secondary`**     | `#F68A4A` | `--secondary`            | Your secondary brand action color.                                                                                  |
| **`text.primary`**        | `#152727` | `--secondary-foreground` | _Inferred._ Dark text is usually needed on this orange secondary for contrast.                                      |
| **`BG.light`**            | `#FFF5EB` | `--muted`                | Used for subtle backgrounds (like skeleton loaders or disabled states).                                             |
| **`text.secondary`**      | `#5B5B5B` | `--muted-foreground`     | Subdued text (labels, help text).                                                                                   |
| **`BG.light`**            | `#FFF5EB` | `--accent`               | Used for hover effects (e.g., ghost buttons).                                                                       |
| **`brand.primary`**       | `#1C3535` | `--accent-foreground`    | Text on accent backgrounds.                                                                                         |
| **`text.primary-2`**      | `#F68A4A` | _(No direct slot)_       | This acts as a text variation; in Tailwind, you might class this as `text-orange-500` rather than a theme variable. |

### Summary for Import

To successfully import this into a Shadcn generator, you essentially need to fill the slots as follows:
- **Background:** `#FFF9F4`
- **Foreground:** `#152727`
- **Card:** `#FFFFFF`
- **Popver:** `#FFFFFF`
- **Primary:** `#1C3535` (Foreground: `#FFFFFF`)
- **Secondary:** `#F68A4A` (Foreground: `#152727`)
- **Muted:** `#FFF5EB` (Foreground: `#5B5B5B`)
- **Accent:** `#FFF5EB` (Foreground: `#1C3535`)
- **Border/Input:** `#5B5B5B` (Consider lowering opacity)
- **Radius:** `1.8rem` (approx 30px)