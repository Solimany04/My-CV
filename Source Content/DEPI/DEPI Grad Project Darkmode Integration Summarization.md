# Dark Mode Integration Technical Documentation

This document provides a comprehensive overview of the **Dark Mode** feature implemented within the `task-management-system`. It outlines the system architecture, global state management, styling methodology, and implementation flow, serving as a technical guide for software engineers and project stakeholders.

---

## 1. Introduction

### Purpose
The **Dark Mode** feature is designed to elevate the user experience of the Task Management System by providing a highly accessible, visually comfortable alternative theme. It reduces eye strain in low-light environments, improves readability, and adheres to modern, premium user interface standards.

### Scope
The theme selection affects the global application shell. It manages two layers of visual styles:
1. **Global Styles**: Controlling primary background, surface, text, and border CSS custom variables.
2. **Component-Level Styles**: Resolving custom, conditional styles in components such as [SideBar](file:///d:/Depi/Graduation%20Project/DEPI-Final-Project-Task-Management-System-/task-management-system/src/components/sideBar.jsx) and [NavBar](file:///d:/Depi/Graduation%20Project/DEPI-Final-Project-Task-Management-System-/task-management-system/src/components/navBar.jsx) that rely on JS-driven theme evaluations.

---

## 2. Architecture & Technology Stack

The Dark Mode feature employs a hybrid styling model that combines React-based state control with standard CSS custom properties for optimized performance and consistency.

```
┌─────────────────────────────────────────────────────────┐
│                    React Application                    │
│                                                         │
│   ┌─────────────────────────────────────────────────┐   │
│   │               DarkModeProvider                  │   │
│   │  (Manages state, updates localStorage & body)   │   │
│   └────────────────────────┬────────────────────────┘   │
│                            │                            │
│              ┌─────────────┴─────────────┐              │
│              ▼                           ▼              │
│   ┌────────────────────┐      ┌────────────────────┐    │
│   │      NavBar        │      │      SideBar       │    │
│   │  (Theme Toggle)    │      │ (Conditional CSS)  │    │
│   └────────────────────┘      └────────────────────┘    │
│                                                         │
└────────────────────────────┬────────────────────────────┘
                             ▼
                ┌─────────────────────────┐
                │    document.body        │
                │  [data-theme="dark"]    │
                └────────────┬────────────┘
                             ▼
                ┌─────────────────────────┐
                │       global.css        │
                │  (CSS Custom Variables) │
                └─────────────────────────┘
```

### Core Technologies
*   **React (Context API & Hooks)**: Facilitates global, lightweight state distribution.
*   **CSS Custom Properties (Variables)**: Powers global, dynamic stylesheet transitions.
*   **`localStorage` API**: Standard web API for persistent client-side data storage.
*   **HTML5 Custom Attributes**: Utilized via the `data-theme` attribute on the `<body>` element.

### Methodology
1.  **React Context API**: By introducing a dedicated `DarkModeContext`, the application avoids "prop drilling." Any component in the DOM tree can directly consume the current theme state and trigger the theme toggler.
2.  **`data-theme` Custom Attribute**: The provider dynamically mounts a `data-theme` attribute (set to `dark` or `light`) on the `document.body`. This acts as a single-source-of-truth selector for CSS styling.
3.  **`localStorage` Persistence**: The chosen theme is saved as a serialized item. Upon subsequent application loads, the client checks `localStorage` first to restore the user's preferred visual theme immediately, preventing flashing of default light-mode settings.

---

## 3. Core Implementation Details

The implementation is structured across three distinct modules: State Management, Global Stylesheet Overrides, and Component Integration.

### A. The Context Provider (`DarkModeContext.jsx`)

The global theme state is declared in `src/context/DarkModeContext.jsx`. The provider initializes state by querying `localStorage` and synchronizes all changes dynamically to both the `document.body` DOM node and local storage.

#### Key Features:
*   **State Lazy Initialization**: Resolves the theme state safely by parsing `'darkMode'` from `localStorage`, defaulting to `false` (light theme).
*   **Side-Effect Synchronization**: Uses `useEffect` to intercept theme changes, updating the `[data-theme]` attribute and `localStorage`.
*   **Custom React Hook**: Exports `useDarkMode()` which abstracts the `useContext` usage, preventing repetitive context imports in components.

```javascript
// src/context/DarkModeContext.jsx
import { createContext, useContext, useState, useEffect } from 'react';

const DarkModeContext = createContext();

export const DarkModeProvider = ({ children }) => {
  const [darkMode, setDarkMode] = useState(() => {
    const savedMode = localStorage.getItem('darkMode');
    return savedMode ? JSON.parse(savedMode) : false;
  });

  useEffect(() => {
    document.body.setAttribute('data-theme', darkMode ? 'dark' : 'light');
    localStorage.setItem('darkMode', JSON.stringify(darkMode));
  }, [darkMode]);

  const toggleDarkMode = () => {
    setDarkMode(prev => !prev);
  };

  return (
    <DarkModeContext.Provider value={{ darkMode, toggleDarkMode }}>
      {children}
    </DarkModeContext.Provider>
  );
};

export const useDarkMode = () => useContext(DarkModeContext);
```

---

### B. Global CSS Overrides (`global.css`)

Dynamic styling is achieved by redefining design tokens as CSS custom properties in `src/styles/global.css`. When the `data-theme` attribute is updated on the `<body>` element, the CSS variables are updated globally.

#### Implementation Strategy:
*   Define variables like `--bg-color`, `--text-color`, and `--surface-color` under the global `:root` selector.
*   Override those exact tokens within the attribute selector `[data-theme="dark"]`.
*   Attach high-performance CSS transitions on `body` for `background-color` and `color` to ensure a premium, smooth fade when themes toggle.

```css
/* src/styles/global.css */

:root {
  /* Neutral Color Tokens */
  --black: #263238;
  --d-grey: #4D4D4D;
  --grey: #717171;
  --l-grey: #89939E;
  --grey-blue: #ABBED1;
  --silver: #F5F7FA;
  --white: #FFFFFF;

  /* Primary Accent Tokens */
  --primary: #28CB8B;

  /* Semantic Theme Variables (Default: Light Mode) */
  --bg-color: var(--silver);
  --text-color: var(--black);
  --surface-color: var(--white);
  --border-color: var(--grey-blue);
}

[data-theme="dark"] {
  /* Overrides for Dark Mode Design Tokens */
  --black: #E0E0E0;
  --d-grey: #B0B0B0;
  --grey: #909090;
  --l-grey: #707070;
  --grey-blue: #505050;
  --silver: #121212;
  --white: #1E1E1E;
  --primary: #4CDA9D;

  /* Semantic Theme Variables (Dark Mode) */
  --bg-color: var(--silver);
  --text-color: var(--black);
  --surface-color: var(--white);
  --border-color: var(--grey-blue);
}

body {
  background-color: var(--bg-color);
  color: var(--text-color);
  transition: background-color 0.3s ease, color 0.3s ease;
}
```

---

### C. Component-Level Integration

Various interactive components consume the `useDarkMode` custom hook. They use the `darkMode` boolean to conditionally compute inline styles or dynamic Tailwind/Bootstrap classes.

#### 1. Theme Toggler Button (`NavBar.jsx`)
The `NavBar` component utilizes `darkMode` state to dynamically render a theme switch button. It displays a golden sun icon (`FaSun`) in dark mode, and a green moon icon (`FaMoon`) in light mode.

```javascript
// src/components/navBar.jsx (Excerpt)
import { useDarkMode } from "../context/DarkModeContext";
import { FaSun, FaMoon } from "react-icons/fa";

const NavBar = () => {
  const { darkMode, toggleDarkMode } = useDarkMode();

  return (
    <nav
      className="navbar navbar-expand-lg shadow-sm"
      style={{
        backgroundColor: darkMode ? "#121212" : "var(--white)",
        borderBottom: darkMode ? "1px solid #333" : "1px solid var(--silver)"
      }}
    >
      {/* ... logo and search controls ... */}
      
      <button
        className="btn p-0 rounded-circle d-flex align-items-center justify-content-center"
        style={{
          width: "36px",
          height: "36px",
          backgroundColor: darkMode ? "#333" : "var(--silver)"
        }}
        onClick={toggleDarkMode}
        aria-label="Toggle Theme"
      >
        {darkMode ? (
          <FaSun size={18} style={{ color: "#FFD700" }} />
        ) : (
          <FaMoon size={18} style={{ color: "var(--primary)" }} />
        )}
      </button>
    </nav>
  );
};
```

#### 2. Layout Elements (`SideBar.jsx`)
The `SideBar` uses Javascript-based styles combined with an internal CSS generator to apply dynamic backgrounds and hover colors depending on the active theme.

```javascript
// src/components/sideBar.jsx (Excerpt)
import { useDarkMode } from "../context/DarkModeContext";

const SideBar = () => {
  const { darkMode } = useDarkMode();

  const baseStyles = {
    width: '250px',
    height: '100vh',
    backgroundColor: darkMode ? '#121212' : '#fff',
    color: darkMode ? '#fff' : '#333',
    borderRight: darkMode ? '1px solid #333' : '1px solid #e0e0e0'
  };

  return (
    <div className="d-flex flex-column flex-shrink-0 p-3 shadow-sm" style={baseStyles}>
      {/* Dynamic styles injected for sub-menu items */}
      <style>{`
        .sidebar-menu-item {
          color: ${darkMode ? '#fff' : '#333'};
        }
        .sidebar-menu-item:hover {
          background-color: ${darkMode ? '#333' : 'rgba(40, 167, 69, 0.1)'};
        }
      `}</style>
      
      {/* Sidebar navigation list items */}
    </div>
  );
};
```

---

## 4. System Flow Diagram

The diagram below details the operational loop when a user interacts with the theme toggle in the application.

```mermaid
sequenceDiagram
    autonumber
    actor User as User Interface
    participant NavBar as NavBar Component
    participant Provider as DarkModeProvider (Context)
    participant LS as Web LocalStorage
    participant Body as Document Body Node
    participant CSS as CSS Engine (global.css)
    participant SideBar as SideBar Component

    User->>NavBar: Clicks Theme Toggle Button
    NavBar->>Provider: Invokes toggleDarkMode()
    Note over Provider: Toggles boolean state:<br/>darkMode = !prev
    Provider->>Body: Sets body[data-theme = "dark"/"light"]
    Provider->>LS: Sets Item 'darkMode' in background
    
    par DOM Render Tree Updates
        Body->>CSS: Recalculates variables (--bg-color, --text-color, etc.)
        Provider->>SideBar: Broadcasts updated boolean state
        SideBar->>SideBar: Re-renders using dark/light inline values
    and Interactive State Updates
        Provider->>NavBar: Broadcasts updated boolean state
        NavBar->>NavBar: Re-renders to show Sun / Moon icon
    end
```

---

## 5. Best Practices & Future Enhancements

### Obsesrved Technical Strengths
*   **State Separation**: The context file is specialized for dark-mode logic and is lightweight, which avoids state overhead or unrelated components re-rendering.
*   **No FOUC (Flash of Unstyled Content)**: Synchronous retrieval from `localStorage` within the React state initializer mitigates major flickering issues during component mounting.
*   **Clean CSS Variable Binding**: Mapping semantic layout components directly to dynamic variables in `global.css` is an industry best practice for design systems.

### Recommended Enhancements
1.  **System Preferences Matching**: Update the initializer to fall back to the operating system's color preferences if no explicit theme choice is saved:
    ```javascript
    const getInitialTheme = () => {
      const savedMode = localStorage.getItem('darkMode');
      if (savedMode !== null) return JSON.parse(savedMode);
      
      // Fallback to system-level settings
      return window.matchMedia('(prefers-color-scheme: dark)').matches;
    };
    ```
2.  **CSS Var Refactoring**: Move the inline CSS values from JavaScript style blocks (e.g., `#121212`, `#333`, `#e0e0e0` inside `sideBar.jsx` and `navBar.jsx`) to semantic CSS variables in `global.css` (e.g., `--sidebar-bg`, `--border-color`). This keeps styles maintainable and clean, moving layout and color decisions out of JSX code.
