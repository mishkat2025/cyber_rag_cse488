const Icon = ({ children }) => (
  <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round"
       strokeLinejoin="round" aria-hidden="true">{children}</svg>
)
export const LeftPanel = () => <Icon><rect x="3" y="4" width="18" height="16" rx="3" /><path d="M9 4v16" /></Icon>
export const RightPanel = () => <Icon><rect x="3" y="4" width="18" height="16" rx="3" /><path d="M15 4v16" /></Icon>
export const Pencil = () => <Icon><path d="M12 4H7a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3v-5" /><path d="M18.4 3.6a2 2 0 0 1 2.8 2.8L13 14.5 9.5 15l.5-3.5z" /></Icon>
export const Send = () => <Icon><path d="M12 19V5M6 11l6-6 6 6" /></Icon>
export const Close = () => <Icon><path d="M6 6l12 12M18 6 6 18" /></Icon>
