# Frontend - DSA Self-Tutor UI

Modern Next.js + TypeScript + Tailwind CSS frontend for the DSA Self-Tutor application.

## Quick Start

```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Open http://localhost:3000
```

## Build & Deploy

```bash
# Build for production
npm run build

# Start production server
npm start
```

## Project Structure

```
app/
├── page.tsx                  # Main tutor interface
├── layout.tsx                # App layout
├── globals.css               # Global styles
└── components/
    ├── ChatMessage.tsx       # Message display
    ├── InputArea.tsx         # Chat input
    ├── HintPanel.tsx         # Hint generator
    └── CodeAnalyzer.tsx      # Code analysis tool

lib/
├── api.ts                    # API client
└── types.ts                  # TypeScript types
```

## Components

### ChatMessage
Displays individual messages in the conversation.

```tsx
<ChatMessage message={message} />
```

### InputArea
Textarea with send button for user messages.

```tsx
<InputArea onSendMessage={handleSendMessage} loading={loading} />
```

### HintPanel
Gets hints for the current problem at selected level.

```tsx
<HintPanel problem={problem} hintLevel={hintLevel} />
```

### CodeAnalyzer
Analyzes code complexity and provides feedback.

```tsx
<CodeAnalyzer code={code} onCodeChange={setCode} problem={problem} />
```

## Features

### 💬 Chat Interface
- Real-time message display
- Automatic scrolling to latest message
- Loading states
- Error handling

### 📊 Code Analysis
- Syntax-highlighted code input
- Complexity analysis
- Performance suggestions
- Quality scoring

### 💡 Hint System
- Level selector (1-5)
- Guided hints
- Next steps suggestions

### 🎨 UI/UX
- Responsive design (mobile, tablet, desktop)
- Dark mode ready
- Tailwind CSS styling
- Smooth animations

## API Client

The `tutorAPI` object provides typed methods:

```typescript
import { tutorAPI } from '@/lib/api';

// Chat
const response = await tutorAPI.chat({
  problem: "...",
  student_message: "...",
  history: [],
  hint_level: 1
});

// Get hints
const hint = await tutorAPI.getHints({
  problem: "...",
  hint_level: 2
});

// Analyze code
const analysis = await tutorAPI.analyzeCode({
  code: "..."
});

// Evaluate code
const evaluation = await tutorAPI.evaluateCode({
  code: "..."
});
```

## Styling

Built with **Tailwind CSS** v4. Classes used:
- Layout: `grid`, `flex`, `space-y-`, `gap-`
- Colors: `indigo`, `blue`, `gray`, `red` schemes
- Spacing: `p-`, `m-`, `px-`, `py-`
- Effects: `shadow`, `rounded`, `border`, `opacity`

## Environment Variables

Create `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

For production:
```
NEXT_PUBLIC_API_URL=https://your-api-domain.com/api
```

## Development

```bash
# Dev server with hot reload
npm run dev

# Type checking
npm run lint

# Build
npm run build

# Format code
npx prettier --write .
```

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers

## Performance

- Optimized with Next.js
- Image optimization
- Code splitting
- Fast page loads

## Accessibility

- Semantic HTML
- ARIA labels where needed
- Keyboard navigation
- Color contrast compliant

## Testing

Manual testing in browser:
1. Enter a DSA problem
2. Send a message
3. Use hint panel
4. Paste code and analyze
5. Evaluate code quality

## Troubleshooting

### Can't connect to backend
- Check backend is running on port 8000
- Verify API URL in `.env.local`
- Check browser console for CORS errors

### Styles not loading
```bash
npm install
npm run dev
```

### TypeScript errors
```bash
npx tsc --noEmit
```

## Deployment

### Vercel (Recommended)
```bash
npm install -g vercel
vercel
```

### Docker
```bash
npm run build
docker build -t dsa-tutor-frontend .
docker run -p 3000:3000 dsa-tutor-frontend
```

### Self-hosted
```bash
npm run build
npm start
```

---

For more information, see the main [README.md](../README.md)
