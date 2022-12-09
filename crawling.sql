create table writing (
    id serial primary key,
    ham varchar(25) null,
    channel varchar(100) null,
    texts text null,
    writer varchar(100) null,
    reg_date varchar null,
    likes int null,
    unlikes int null,
    link varchar(500) null
);

create table declaration(
    id serial primary key,
    link varchar(500) null,
    writer varchar(100) null,
    reg_date varchar null,
    channel varchar(100) null
);