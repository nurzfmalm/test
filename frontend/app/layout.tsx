import './globals.css';
import React from 'react';

export const metadata = {
  title: 'Aegis Protocol',
  description: 'Hackathon MVP dashboard',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
