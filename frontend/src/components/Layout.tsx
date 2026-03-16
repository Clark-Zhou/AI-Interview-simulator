// 该文件负责提供页面通用布局与顶部导航。
import { Link } from "react-router-dom";
import type { PropsWithChildren } from "react";

export function Layout({ children }: PropsWithChildren) {
  return (
    <>
      <main>
        <header className="page-section">
          <h1 className="page-title">AI Interview Simulator</h1>
          <nav>
            <Link to="/">New Session</Link> | <Link to="/history">History</Link>
          </nav>
        </header>
        {children}
      </main>
    </>
  );
}


