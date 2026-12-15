KJXQZ
=====

.. meta::
   :description: Find words you can play with the letters on your rack and the letters already on the board. Use KJXQZ from Python or the command line.

Suppose the word *at* is on the board and you have just one letter left,
an *e*. You could add it to the end and make *ate*. Or you could put it
at the beginning and make *eat*.

Type ``e at`` into `KJXQZ.com <https://www.kjxqz.com/>`_ or install
``kjxqz`` from `PyPI <https://pypi.org/project/kjxqz/>`_:

.. code-block:: console

   $ python -m pip install kjxqz
   $ kjxqz search e at
   ate
   eat
   at

Why is *at* in the results? KJXQZ doesn't require you to use all your
letters. In this case you can spell *at* without using any of them.

Searching in Python
-------------------

Call ``load()`` once to load the word list. Pass the letters on your rack
as ``letters`` and the letters on the board as ``contains``.

>>> import kjxqz
>>> graph = kjxqz.load()
>>> kjxqz.search(letters='e', contains='at')
['ate', 'eat', 'at']

Now suppose there's room for just one letter before *at* and none after
it. Use an underscore for the empty square and periods to mark the ends
of the word.

>>> kjxqz.search('e', '._at.')
['eat']
>>> kjxqz.search('e', '.at_.')
['ate']

A blank tile
------------

A question mark on your rack stands for any letter. Suppose the board
reads ``a_ar_`` and you have an *l* and a blank. What can you play?

>>> kjxqz.search('l?', '.a_ar_.')
['alarm', 'alary']

The *l* goes in the first empty square. The blank can be an *m* or a *y*.
From the command line, quote the question mark so your shell won't treat
it as a filename pattern:

.. code-block:: console

   $ kjxqz search 'l?' '.a_ar_.'
   alarm
   alary

KJXQZ |release| is available under the Apache License, Version 2.0.
You can `browse the source <https://github.com/grantjenks/kjxqz.com>`_
or `report a bug <https://github.com/grantjenks/kjxqz.com/issues>`_ on GitHub.

.. toctree::
   :hidden:

   reference
