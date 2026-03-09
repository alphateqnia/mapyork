import React, {useState} from 'react'

const Header = () => {
  const [MenuIsOpen, setMenuIsOpen] = useState(false);

  return (
    <header className='mb-5'>
      {/* Desktop Navigation */}
      <div>
        <a href="/" className='m-3 justify-center'> Home </a>
        <a href="/blog" className='m-3 justify-center'> Blog </a>
        <a href="/parks" className='m-3 justify-center'> Parks </a>
        <a href="/libraries" className='m-3 justify-center'> Libraries </a>
      </div>
      
      {/* Mobile-optimized Navigation */}
    </header>
  )
}

export default Header